"""Automated tests for VeriCode Python preprocessing module."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from preprocessing.normalization import (
    CHAR_TOKEN,
    IDENTIFIER_TOKEN,
    NUMBER_TOKEN,
    STRING_TOKEN,
    generate_five_grams,
    normalize_and_build_five_grams,
    normalize_tokens,
    resolve_matched_lines,
)
from preprocessing.prepare import (
    MAX_FILE_SIZE_BYTES,
    MAX_FILES_PER_RUN,
    WARNING_FILE_SIZE_BYTES,
    export_preprocessed_json,
    prepare_files,
    validate_file,
)
from preprocessing.tokenization import tokenize_cpp


FIXTURES_DIR = Path(__file__).parent / "fixtures" / "preprocessing"


class TestTokenization:
    def test_removes_single_and_multiline_comments(self) -> None:
        code = """
        // single line comment
        int a = 1; /* multi
        line comment */
        return a;
        """
        tokens = tokenize_cpp(code)
        values = [t.value for t in tokens]
        assert values == ["int", "a", "=", "1", ";", "return", "a", ";"]
        assert all("//" not in v and "/*" not in v for v in values)

    def test_removes_preprocessor_by_default_and_can_include(self) -> None:
        code = "#include <iostream>\nint x = 0;\n"
        default_values = [t.value for t in tokenize_cpp(code)]
        assert "#" not in default_values
        assert "include" not in default_values
        assert default_values == ["int", "x", "=", "0", ";"]

        with_preproc = [t.value for t in tokenize_cpp(code, include_preprocessor=True)]
        assert "include" in with_preproc
        assert "<iostream>" in with_preproc

    def test_preserves_one_based_line_numbers_with_crlf(self) -> None:
        code = "int a = 1;\r\n\r\n// comment\r\nreturn a;\r\n"
        tokens = tokenize_cpp(code)
        assert [(t.value, t.line) for t in tokens] == [
            ("int", 1),
            ("a", 1),
            ("=", 1),
            ("1", 1),
            (";", 1),
            ("return", 4),
            ("a", 4),
            (";", 4),
        ]

    def test_merges_adjacent_string_and_char_fragments(self) -> None:
        code = 'char c = \'A\'; string s = "Hello, world!\\n";'
        tokens = tokenize_cpp(code)
        values = [t.value for t in tokens]
        assert "'A'" in values
        assert '"Hello, world!\\n"' in values

    def test_empty_and_whitespace_only_source(self) -> None:
        assert tokenize_cpp("") == []
        assert tokenize_cpp("   \n\t\r\n  ") == []


class TestNormalizationAndFiveGrams:
    def test_variable_renaming_comments_and_whitespace_match(self) -> None:
        s1 = (FIXTURES_DIR / "student1.cpp").read_text(encoding="utf-8")
        s2 = (FIXTURES_DIR / "student2.cpp").read_text(encoding="utf-8")

        n1 = normalize_and_build_five_grams(tokenize_cpp(s1))
        n2 = normalize_and_build_five_grams(tokenize_cpp(s2))

        assert n1.tokens == n2.tokens
        assert [list(g.tokens) for g in n1.five_grams] == [
            list(g.tokens) for g in n2.five_grams
        ]
        assert n1.unique_five_grams == n2.unique_five_grams
        assert not n1.review_required
        assert not n2.review_required

    def test_preserves_keywords_operators_and_library_names(self) -> None:
        code = """
        int main() {
            int total = 10;
            total = total + 5;
            std::cout << total << std::endl;
            return 0;
        }
        """
        tokens, _ = normalize_tokens(tokenize_cpp(code))
        assert "int" in tokens
        assert "main" in tokens
        assert "std" in tokens
        assert "cout" in tokens
        assert "endl" in tokens
        assert "return" in tokens
        assert "=" in tokens
        assert "+" in tokens
        assert IDENTIFIER_TOKEN in tokens
        assert NUMBER_TOKEN in tokens
        assert "total" not in tokens

    def test_normalizes_number_string_and_char_literals(self) -> None:
        src = (FIXTURES_DIR / "literals_and_strings.cpp").read_text(encoding="utf-8")
        normalized = normalize_and_build_five_grams(tokenize_cpp(src))
        assert NUMBER_TOKEN in normalized.tokens
        assert STRING_TOKEN in normalized.tokens
        assert CHAR_TOKEN in normalized.tokens
        assert "42" not in normalized.tokens
        assert "3.14" not in normalized.tokens
        assert "count" not in normalized.tokens
        assert "greeting" not in normalized.tokens
        assert "grade" not in normalized.tokens

    def test_five_gram_exact_sequence(self) -> None:
        # Matches docs/ALGORITHM.md §4 example
        tokens = ["int", "x", "=", "10", ";", "return", "x", ";"]
        lines = [1, 1, 1, 1, 1, 2, 2, 2]
        grams = generate_five_grams(tokens, lines)
        assert [g.text for g in grams] == [
            "int x = 10 ;",
            "x = 10 ; return",
            "= 10 ; return x",
            "10 ; return x ;",
        ]
        assert grams[0].lines == (1,)
        assert grams[1].lines == (1, 2)

    def test_fewer_than_five_tokens_flagged_for_review(self) -> None:
        src = (FIXTURES_DIR / "short.cpp").read_text(encoding="utf-8")
        normalized = normalize_and_build_five_grams(tokenize_cpp(src))
        assert len(normalized.tokens) == 3
        assert normalized.five_grams == []
        assert normalized.unique_five_grams == []
        assert normalized.review_required is True
        assert "fewer_than_five_tokens" in normalized.flags

    def test_comments_only_flagged_no_tokens(self) -> None:
        src = (FIXTURES_DIR / "comments_only.cpp").read_text(encoding="utf-8")
        normalized = normalize_and_build_five_grams(tokenize_cpp(src))
        assert normalized.tokens == []
        assert normalized.five_grams == []
        assert normalized.review_required is True
        assert "no_tokens" in normalized.flags

    def test_exactly_five_tokens_produces_one_five_gram(self) -> None:
        normalized = normalize_and_build_five_grams(tokenize_cpp("int x = 1;"))
        assert len(normalized.tokens) == 5
        assert len(normalized.five_grams) == 1
        assert normalized.review_required is False
        assert normalized.unique_five_grams == ["int IDENTIFIER = NUMBER ;"]

    def test_resolve_matched_lines(self) -> None:
        s1 = (FIXTURES_DIR / "student1.cpp").read_text(encoding="utf-8")
        normalized = normalize_and_build_five_grams(tokenize_cpp(s1))
        five_grams = [list(g.tokens) for g in normalized.five_grams]
        five_gram_lines = [list(g.lines) for g in normalized.five_grams]
        first_gram_text = normalized.five_grams[0].text
        matched = resolve_matched_lines(five_grams, five_gram_lines, [first_gram_text])
        assert matched == list(normalized.five_grams[0].lines)
        assert all(isinstance(n, int) and n >= 1 for n in matched)
        assert resolve_matched_lines(five_grams, five_gram_lines, []) == []

    def test_generate_five_grams_validation_errors(self) -> None:
        with pytest.raises(ValueError):
            generate_five_grams(["a"], [1], n=0)
        with pytest.raises(ValueError):
            generate_five_grams(["a", "b"], [1], n=5)


class TestFileValidationAndPipeline:
    def test_invalid_extension_rejected(self) -> None:
        record, source = validate_file(FIXTURES_DIR / "invalid.txt", "S001")
        assert source is None
        assert record.status == "invalid"
        assert "invalid_extension" in record.flags
        assert record.error is not None

    def test_missing_file_rejected(self, tmp_path: Path) -> None:
        record, source = validate_file(tmp_path / "does_not_exist.cpp", "S001")
        assert source is None
        assert record.status == "invalid"
        assert "missing_file" in record.flags

    def test_empty_file_rejected_safely(self) -> None:
        record, source = validate_file(FIXTURES_DIR / "empty.cpp", "S001")
        assert source is None
        assert record.status == "invalid"
        assert record.review_required is True
        assert "empty_file" in record.flags

    def test_binary_null_byte_file_rejected(self, tmp_path: Path) -> None:
        bad = tmp_path / "binary.cpp"
        bad.write_bytes(b"int main() {\x00 return 0; }")
        record, source = validate_file(bad, "S001")
        assert source is None
        assert record.status == "invalid"
        assert "binary_file" in record.flags

    def test_non_utf8_file_rejected(self, tmp_path: Path) -> None:
        bad = tmp_path / "bad_encoding.cpp"
        bad.write_bytes(b"\xff\xfe\xfa\xfb")
        record, source = validate_file(bad, "S001")
        assert source is None
        assert record.status == "invalid"
        assert "encoding_error" in record.flags

    def test_file_size_warning_and_max_limit(self, tmp_path: Path) -> None:
        warn_file = tmp_path / "warn.cpp"
        warn_file.write_text("int x = 1;\n" + ("// padding\n" * 10_000), encoding="utf-8")
        assert WARNING_FILE_SIZE_BYTES < warn_file.stat().st_size <= MAX_FILE_SIZE_BYTES

        record, source = validate_file(warn_file, "S001")
        assert source is not None
        assert record.status == "valid"
        assert len(record.warnings) == 1

        big_file = tmp_path / "too_big.cpp"
        big_file.write_bytes(b"a" * (MAX_FILE_SIZE_BYTES + 1))
        big_record, big_source = validate_file(big_file, "S002")
        assert big_source is None
        assert big_record.status == "invalid"
        assert "file_too_large" in big_record.flags

    def test_utf8_bom_supported(self, tmp_path: Path) -> None:
        bom_file = tmp_path / "bom.cpp"
        bom_file.write_text("int main() { return 0; }\n", encoding="utf-8-sig")
        record, source = validate_file(bom_file, "S001")
        assert source is not None
        assert record.status == "valid"
        assert not source.startswith("\ufeff")

    def test_max_files_per_run_enforced(self, tmp_path: Path) -> None:
        files = []
        for idx in range(MAX_FILES_PER_RUN + 1):
            p = tmp_path / f"s{idx:04d}.cpp"
            files.append(p)
        payload = prepare_files(files)
        assert payload["submissions"] == []
        assert payload["summary"]["total_inputs"] == MAX_FILES_PER_RUN + 1
        assert any("exceeding the maximum" in err for err in payload["errors"])

    def test_duplicate_file_path_flagged_without_stopping_batch(self) -> None:
        s1 = FIXTURES_DIR / "student1.cpp"
        s3 = FIXTURES_DIR / "student3.cpp"
        payload = prepare_files([s1, s1, s3])
        assert payload["summary"]["total_inputs"] == 3
        assert payload["summary"]["valid_count"] == 2
        assert payload["summary"]["invalid_count"] == 1
        assert payload["submissions"][1]["flags"] == ["duplicate_file"]

    def test_prepare_files_batch_and_json_export(self, tmp_path: Path) -> None:
        payload = prepare_files([FIXTURES_DIR])
        summary = payload["summary"]
        assert summary["total_inputs"] == 8
        assert summary["valid_count"] == 6
        assert summary["invalid_count"] == 2  # empty.cpp, invalid.txt
        assert summary["expected_pairs"] == 6 * 5 // 2

        by_name = {item["filename"]: item for item in payload["submissions"]}
        ids = [item["submission_id"] for item in payload["submissions"]]
        assert len(ids) == len(set(ids))
        assert ids[0] == "S001"

        # Renamed variables match exactly
        assert by_name["student1.cpp"]["unique_five_grams"] == by_name["student2.cpp"]["unique_five_grams"]
        # Different algorithm differs
        assert by_name["student1.cpp"]["unique_five_grams"] != by_name["student3.cpp"]["unique_five_grams"]
        # Short and comments-only files are flagged
        assert by_name["short.cpp"]["review_required"] is True
        assert "fewer_than_five_tokens" in by_name["short.cpp"]["flags"]
        assert by_name["comments_only.cpp"]["review_required"] is True
        assert "no_tokens" in by_name["comments_only.cpp"]["flags"]
        # Line mapping length matches token count
        for item in payload["submissions"]:
            assert len(item["line_mapping"]) == item["token_count"]
            assert len(item["five_grams"]) == item["five_gram_count"]
            assert len(item["five_gram_lines"]) == item["five_gram_count"]

        out_path = export_preprocessed_json(payload, tmp_path / "out.json")
        loaded = json.loads(out_path.read_text(encoding="utf-8"))
        assert loaded["schema_version"] == "1.0"
        assert loaded["summary"] == summary
