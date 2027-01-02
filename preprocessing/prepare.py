"""File reading, validation, batch preprocessing, and JSON export for VeriCode."""

from __future__ import annotations

import argparse
import json
import os
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from .normalization import (
    CHAR_TOKEN,
    DEFAULT_FIVE_GRAM_SIZE,
    IDENTIFIER_TOKEN,
    NUMBER_TOKEN,
    PRESERVED_LIBRARY_NAMES,
    STRING_TOKEN,
    normalize_and_build_five_grams,
)
from .tokenization import tokenize_cpp


SCHEMA_VERSION = "1.0"
ALLOWED_EXTENSIONS: frozenset[str] = frozenset({".cpp"})
MAX_FILE_SIZE_BYTES = 1_048_576  # 1 MB (per docs/PROJECT_PROPOSAL.md §8.1)
WARNING_FILE_SIZE_BYTES = 102_400  # 100 KB warning threshold
MAX_FILES_PER_RUN = 500


@dataclass
class SubmissionRecord:
    """Validated and preprocessed record for one input submission."""

    submission_id: str
    filename: str
    file_path: str
    size_bytes: int
    status: str  # "valid" or "invalid"
    review_required: bool = False
    flags: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    error: str | None = None
    token_count: int = 0
    five_gram_count: int = 0
    unique_five_gram_count: int = 0
    tokens: list[str] = field(default_factory=list)
    line_mapping: list[int] = field(default_factory=list)
    five_grams: list[list[str]] = field(default_factory=list)
    unique_five_grams: list[str] = field(default_factory=list)
    five_gram_lines: list[list[int]] = field(default_factory=list)


def _format_path(path: Path) -> str:
    """Format a path with forward slashes for portable JSON output."""
    try:
        rel = path.resolve().relative_to(Path.cwd().resolve())
        return rel.as_posix()
    except ValueError:
        return path.as_posix()


def validate_file(
    path: str | Path,
    submission_id: str,
    *,
    max_file_size_bytes: int = MAX_FILE_SIZE_BYTES,
    warning_file_size_bytes: int = WARNING_FILE_SIZE_BYTES,
) -> tuple[SubmissionRecord, str | None]:
    """Validate and read a single C++ submission without crashing the batch.

    Returns ``(record, source_text)``. When validation fails, ``source_text`` is
    ``None`` and ``record.status == "invalid"`` with a descriptive ``error``.
    """
    file_path = Path(path)
    display_path = _format_path(file_path)

    def invalid(error_msg: str, size_bytes: int = 0, flag: str | None = None) -> tuple[SubmissionRecord, None]:
        flags = [flag] if flag else []
        return (
            SubmissionRecord(
                submission_id=submission_id,
                filename=file_path.name,
                file_path=display_path,
                size_bytes=size_bytes,
                status="invalid",
                review_required=True,
                flags=flags,
                error=error_msg,
            ),
            None,
        )

    if not file_path.exists():
        return invalid(f"{file_path.name}: File not found.", flag="missing_file")

    if not file_path.is_file():
        return invalid(f"{file_path.name}: Path is not a file.", flag="not_a_file")

    if file_path.suffix.lower() not in ALLOWED_EXTENSIONS:
        return invalid(
            f"{file_path.name}: Invalid file extension '{file_path.suffix}'. Only .cpp files are supported.",
            flag="invalid_extension",
        )

    try:
        size_bytes = file_path.stat().st_size
    except OSError as exc:
        return invalid(f"{file_path.name}: Unable to inspect file ({exc}).", flag="unreadable_file")

    if size_bytes > max_file_size_bytes:
        return invalid(
            f"{file_path.name}: File size ({size_bytes} bytes) exceeds maximum limit of {max_file_size_bytes} bytes (1 MB).",
            size_bytes=size_bytes,
            flag="file_too_large",
        )

    try:
        raw_bytes = file_path.read_bytes()
    except OSError as exc:
        return invalid(
            f"{file_path.name}: Unable to read file ({exc}).",
            size_bytes=size_bytes,
            flag="unreadable_file",
        )

    try:
        source = raw_bytes.decode("utf-8-sig")
    except UnicodeDecodeError:
        return invalid(
            f"{file_path.name}: Unable to decode file as UTF-8.",
            size_bytes=len(raw_bytes),
            flag="encoding_error",
        )

    if "\x00" in source:
        return invalid(
            f"{file_path.name}: File contains null bytes and is not valid C++ source text.",
            size_bytes=len(raw_bytes),
            flag="binary_file",
        )

    if not source.strip():
        return invalid(
            f"{file_path.name}: File is empty.",
            size_bytes=len(raw_bytes),
            flag="empty_file",
        )

    warnings: list[str] = []
    if len(raw_bytes) > warning_file_size_bytes:
        warnings.append(
            f"{file_path.name}: File exceeds {warning_file_size_bytes // 1024} KB warning threshold ({len(raw_bytes)} bytes)."
        )

    record = SubmissionRecord(
        submission_id=submission_id,
        filename=file_path.name,
        file_path=display_path,
        size_bytes=len(raw_bytes),
        status="valid",
        warnings=warnings,
    )
    return record, source


def collect_input_paths(inputs: Sequence[str | Path]) -> list[Path]:
    """Expand files and directories into a deterministically ordered path list."""
    collected: list[Path] = []
    for raw in inputs:
        p = Path(raw)
        if p.is_dir():
            children = sorted(
                (child for child in p.iterdir() if child.is_file()),
                key=lambda item: item.name.casefold(),
            )
            collected.extend(children)
        else:
            collected.append(p)
    return collected


def prepare_files(
    inputs: Sequence[str | Path],
    *,
    five_gram_size: int = DEFAULT_FIVE_GRAM_SIZE,
    include_preprocessor: bool = False,
    max_file_size_bytes: int = MAX_FILE_SIZE_BYTES,
    warning_file_size_bytes: int = WARNING_FILE_SIZE_BYTES,
    max_files_per_run: int = MAX_FILES_PER_RUN,
) -> dict[str, Any]:
    """Run the full preprocessing pipeline over a batch of C++ files.

    Assigns sequential unique submission IDs (``S001``, ``S002``, ...) and
    records validation errors, warnings, and manual-review flags without
    aborting the batch when individual files fail validation.
    """
    paths = collect_input_paths(inputs)
    batch_errors: list[str] = []

    if len(paths) > max_files_per_run:
        batch_errors.append(
            f"Batch contains {len(paths)} files, exceeding the maximum of {max_files_per_run} files per run."
        )
        return {
            "schema_version": SCHEMA_VERSION,
            "config": {
                "five_gram_size": five_gram_size,
                "include_preprocessor": include_preprocessor,
                "max_file_size_bytes": max_file_size_bytes,
                "warning_file_size_bytes": warning_file_size_bytes,
                "max_files_per_run": max_files_per_run,
                "identifier_token": IDENTIFIER_TOKEN,
                "number_token": NUMBER_TOKEN,
                "string_token": STRING_TOKEN,
                "char_token": CHAR_TOKEN,
                "preserved_library_names": sorted(PRESERVED_LIBRARY_NAMES),
            },
            "summary": {
                "total_inputs": len(paths),
                "valid_count": 0,
                "invalid_count": 0,
                "review_required_count": 0,
                "warning_count": 0,
                "expected_pairs": 0,
            },
            "submissions": [],
            "errors": batch_errors,
        }

    records: list[SubmissionRecord] = []
    seen_paths: set[str] = set()
    id_counter = 1

    for path in paths:
        submission_id = f"S{id_counter:03d}"
        id_counter += 1

        try:
            dedup_key = os.path.normcase(str(path.resolve()))
        except OSError:
            dedup_key = os.path.normcase(str(path))

        if dedup_key in seen_paths:
            msg = f"{path.name}: Duplicate input file path."
            batch_errors.append(msg)
            records.append(
                SubmissionRecord(
                    submission_id=submission_id,
                    filename=path.name,
                    file_path=_format_path(path),
                    size_bytes=0,
                    status="invalid",
                    review_required=True,
                    flags=["duplicate_file"],
                    error=msg,
                )
            )
            continue
        seen_paths.add(dedup_key)

        record, source = validate_file(
            path,
            submission_id,
            max_file_size_bytes=max_file_size_bytes,
            warning_file_size_bytes=warning_file_size_bytes,
        )

        if source is not None:
            raw_tokens = tokenize_cpp(
                source,
                include_preprocessor=include_preprocessor,
            )
            normalized = normalize_and_build_five_grams(
                raw_tokens,
                n=five_gram_size,
            )
            record.token_count = len(normalized.tokens)
            record.five_gram_count = len(normalized.five_grams)
            record.unique_five_gram_count = len(normalized.unique_five_grams)
            record.tokens = normalized.tokens
            record.line_mapping = normalized.line_mapping
            record.five_grams = [list(gram.tokens) for gram in normalized.five_grams]
            record.unique_five_grams = normalized.unique_five_grams
            record.five_gram_lines = [list(gram.lines) for gram in normalized.five_grams]
            record.review_required = normalized.review_required
            record.flags.extend(normalized.flags)
        elif record.error:
            batch_errors.append(record.error)

        records.append(record)

    valid_count = sum(1 for r in records if r.status == "valid")
    invalid_count = len(records) - valid_count
    review_required_count = sum(1 for r in records if r.review_required)
    warning_count = sum(len(r.warnings) for r in records)
    expected_pairs = valid_count * (valid_count - 1) // 2

    return {
        "schema_version": SCHEMA_VERSION,
        "config": {
            "five_gram_size": five_gram_size,
            "include_preprocessor": include_preprocessor,
            "max_file_size_bytes": max_file_size_bytes,
            "warning_file_size_bytes": warning_file_size_bytes,
            "max_files_per_run": max_files_per_run,
            "identifier_token": IDENTIFIER_TOKEN,
            "number_token": NUMBER_TOKEN,
            "string_token": STRING_TOKEN,
            "char_token": CHAR_TOKEN,
            "preserved_library_names": sorted(PRESERVED_LIBRARY_NAMES),
        },
        "summary": {
            "total_inputs": len(records),
            "valid_count": valid_count,
            "invalid_count": invalid_count,
            "review_required_count": review_required_count,
            "warning_count": warning_count,
            "expected_pairs": expected_pairs,
        },
        "submissions": [asdict(r) for r in records],
        "errors": batch_errors,
    }


def export_preprocessed_json(payload: dict[str, Any], output_path: str | Path) -> Path:
    """Write a preprocessing payload to a UTF-8 JSON file."""
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return target


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point: ``python -m preprocessing.prepare <inputs...> -o <out.json>``."""
    parser = argparse.ArgumentParser(
        description="Preprocess C++ submissions into normalized tokens and five-grams."
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        help="One or more .cpp files or directories containing submissions.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="results/preprocessed.json",
        help="Output JSON file path (default: results/preprocessed.json).",
    )
    parser.add_argument(
        "--include-preprocessor",
        action="store_true",
        help="Include preprocessor directives (#include, #define, etc.) in token output.",
    )
    parser.add_argument(
        "--gram-size",
        type=int,
        default=DEFAULT_FIVE_GRAM_SIZE,
        help=f"Token n-gram window size (default: {DEFAULT_FIVE_GRAM_SIZE}).",
    )
    args = parser.parse_args(argv)

    payload = prepare_files(
        args.inputs,
        five_gram_size=args.gram_size,
        include_preprocessor=args.include_preprocessor,
    )
    output_path = export_preprocessed_json(payload, args.output)
    summary = payload["summary"]
    print(
        f"Preprocessed {summary['total_inputs']} input(s): "
        f"{summary['valid_count']} valid, {summary['invalid_count']} invalid, "
        f"{summary['review_required_count']} flagged for review, "
        f"{summary['warning_count']} warning(s). "
        f"Output saved to {output_path}"
    )
    return 1 if summary["total_inputs"] > 0 and summary["valid_count"] == 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
