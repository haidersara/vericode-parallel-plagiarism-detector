# VeriCode — Preprocessing & Normalization Rules

This document defines the exact C++ preprocessing, tokenization, normalization, five-gram generation, validation limits, and JSON output format implemented in `preprocessing/`.

All four execution modes (**Sequential**, **OpenMP**, **MPI**, and **Hybrid**) must consume this identical preprocessed output.

---

## 1. Input Validation Rules

Implemented in `preprocessing/prepare.py` (aligned with [PROJECT_PROPOSAL.md](PROJECT_PROPOSAL.md) §8.1):

| Rule | Limit / Behavior | Flag |
|---|---|---|
| Allowed extension | `.cpp` (case-insensitive) | `invalid_extension` |
| Max file size | **1 MB** (`1,048,576` bytes) | `file_too_large` |
| Warning threshold | **> 100 KB** (`102,400` bytes); accepted with warning | — (recorded in `warnings`) |
| Max files per run | **500** files | batch-level error in `errors` |
| Encoding | `utf-8-sig` (UTF-8 with optional BOM) | `encoding_error` |
| Binary / null bytes | Rejected if `\x00` appears | `binary_file` |
| Empty / whitespace-only | Marked invalid, `review_required: true`, batch continues | `empty_file` |
| Duplicate file path | Case-insensitive resolved path; skipped with error | `duplicate_file` |
| Missing / unreadable | Recorded cleanly without aborting batch | `missing_file` / `unreadable_file` |
| Submission IDs | Sequential unique IDs: `S001`, `S002`, ... | — |

Individual file failures never stop the rest of the batch.

---

## 2. Tokenization Policy

Implemented in `preprocessing/tokenization.py` using Pygments `CppLexer`:

- **Kept:** meaningful programming tokens, preserving exact token order and **1-based** original source line numbers (handles `\n`, `\r\n`, and `\r`).
- **Removed:**
  - Single-line comments (`// ...`)
  - Multi-line comments (`/* ... */`)
  - Doc comments and irrelevant whitespace
  - Preprocessor directives (`#include`, `#define`, etc.) by default, to avoid inflating similarity from boilerplate headers (can be enabled with `--include-preprocessor`).
- **Merged literals:** Pygments emits string and character literals in fragments (e.g., `"`, `Hello`, `\n`, `"`). Adjacent fragments of the same literal group are merged into one logical token so literal length does not skew five-gram counts.

---

## 3. Normalization Policy

Implemented in `preprocessing/normalization.py`:

| Token Category | Normalized Output | Example |
|---|---|---|
| Keywords (`int`, `for`, `if`, `return`, `using`, `namespace`, ...) | Preserved as-is | `int` → `int` |
| Operators & Punctuation (`=`, `+`, `<`, `;`, `{`, `}`, ...) | Preserved as-is | `+` → `+` |
| Built-in names (`Token.Name.Builtin`) | Preserved as-is | — |
| Numeric literals (int, float, hex, etc.) | `NUMBER` | `10`, `3.14` → `NUMBER` |
| String literals | `STRING` | `"Hello!\n"` → `STRING` |
| Character literals | `CHAR` | `'A'` → `CHAR` |
| Preserved C++ entry/library names | Preserved as-is | `main`, `std`, `cout`, `cin`, `cerr`, `clog`, `endl`, `string`, `wstring`, `vector`, `unordered_map`, `unordered_set`, `stringstream`, `ifstream`, `ofstream`, `printf`, `scanf`, `nullptr`, `true`, `false` |
| All other identifiers (user variables, functions, classes, namespaces) | `IDENTIFIER` | `total`, `result`, `a`, `x` → `IDENTIFIER` |

> **Why common names like `count`, `size`, `min`, `max`, `end` are NOT preserved:** students frequently use these as variable names; normalizing them ensures variable renaming is still detected.

---

## 4. Five-Gram Generation & Edge Cases

- Consecutive sliding windows of **5 normalized tokens** (`DEFAULT_FIVE_GRAM_SIZE = 5`).
- Each five-gram tracks:
  - Token tuple (e.g., `["int", "IDENTIFIER", "=", "NUMBER", ";"]`)
  - Space-joined string form (for Sara's C++ `std::unordered_set<std::string>`)
  - Sorted unique **1-based** original line numbers spanned by those 5 tokens (for Khadijah's `code_viewer.normalize_matched_lines`)
- **Duplicate five-grams** are deduplicated into `unique_five_grams` (preserving first-seen order) for Jaccard set comparison.
- **Short files:**
  - `0` tokens (e.g., comments only): `five_grams = []`, `review_required = true`, flag `no_tokens`.
  - `1–4` tokens: `five_grams = []`, `review_required = true`, flag `fewer_than_five_tokens`.

---

## 5. JSON Exchange Schema (`schema_version: "1.0"`)

Produced by `python -m preprocessing.prepare <inputs...> -o <output.json>`:

```json
{
  "schema_version": "1.0",
  "config": {
    "five_gram_size": 5,
    "include_preprocessor": false,
    "max_file_size_bytes": 1048576,
    "warning_file_size_bytes": 102400,
    "max_files_per_run": 500,
    "identifier_token": "IDENTIFIER",
    "number_token": "NUMBER",
    "string_token": "STRING",
    "char_token": "CHAR",
    "preserved_library_names": [
      "cerr",
      "cin",
      "clog",
      "cout",
      "endl",
      "false",
      "ifstream",
      "main",
      "nullptr",
      "ofstream",
      "printf",
      "scanf",
      "std",
      "string",
      "stringstream",
      "true",
      "unordered_map",
      "unordered_set",
      "vector",
      "wstring"
    ]
  },
  "summary": {
    "total_inputs": 3,
    "valid_count": 3,
    "invalid_count": 0,
    "review_required_count": 0,
    "warning_count": 0,
    "expected_pairs": 3
  },
  "submissions": [
    {
      "submission_id": "S001",
      "filename": "student1.cpp",
      "file_path": "tests/fixtures/preprocessing/student1.cpp",
      "size_bytes": 182,
      "status": "valid",
      "review_required": false,
      "flags": [],
      "warnings": [],
      "error": null,
      "token_count": 29,
      "five_gram_count": 25,
      "unique_five_gram_count": 25,
      "tokens": ["using", "namespace", "std", ";", "int"],
      "line_mapping": [2, 2, 2, 2, 5],
      "five_grams": [["using", "namespace", "std", ";", "int"]],
      "unique_five_grams": ["using namespace std ; int"],
      "five_gram_lines": [[2, 5]]
    }
  ],
  "errors": []
}
```

### Integration Notes for Teammates

- **Sara (Scoring / OpenMP):** Load `unique_five_grams` directly into `Submission::fiveGrams` (`std::unordered_set<std::string>`). Use `submission_id` and `review_required`.
- **Ismail (MPI / Hybrid):** Distribute pairs from `submissions` where `status == "valid"`, reusing Sara's `calculateSimilarity()`.
- **Khadijah (Dashboard / Validation):**
  - `five_grams` matches `reference_five_grams` format in `docs/SYSTEM_VALIDATION.md`.
  - Use `preprocessing.normalization.resolve_matched_lines(five_grams, five_gram_lines, matching_five_grams)` to produce sorted 1-based `matched_lines_a` / `matched_lines_b` for `code_viewer.py`.
  - Align `app/components/input_handler.py` file-size limit (currently 5 MB) with the agreed 1 MB limit in `PROJECT_PROPOSAL.md`.
