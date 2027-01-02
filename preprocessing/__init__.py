"""VeriCode C++ preprocessing package.

Provides file validation, Pygments-based C++ tokenization, consistent token
normalization, five-gram generation, and batch JSON export.

Import submodules directly (for example ``from preprocessing.prepare import
prepare_files``) or access package-level attributes loaded lazily on demand.
"""

from __future__ import annotations

from importlib import import_module
from typing import Any

_EXPORTS: dict[str, tuple[str, str]] = {
    "SourceToken": (".tokenization", "SourceToken"),
    "tokenize_cpp": (".tokenization", "tokenize_cpp"),
    "CHAR_TOKEN": (".normalization", "CHAR_TOKEN"),
    "DEFAULT_FIVE_GRAM_SIZE": (".normalization", "DEFAULT_FIVE_GRAM_SIZE"),
    "IDENTIFIER_TOKEN": (".normalization", "IDENTIFIER_TOKEN"),
    "NUMBER_TOKEN": (".normalization", "NUMBER_TOKEN"),
    "PRESERVED_LIBRARY_NAMES": (".normalization", "PRESERVED_LIBRARY_NAMES"),
    "STRING_TOKEN": (".normalization", "STRING_TOKEN"),
    "FiveGram": (".normalization", "FiveGram"),
    "NormalizedSubmission": (".normalization", "NormalizedSubmission"),
    "generate_five_grams": (".normalization", "generate_five_grams"),
    "normalize_and_build_five_grams": (
        ".normalization",
        "normalize_and_build_five_grams",
    ),
    "normalize_token": (".normalization", "normalize_token"),
    "normalize_tokens": (".normalization", "normalize_tokens"),
    "resolve_matched_lines": (".normalization", "resolve_matched_lines"),
    "ALLOWED_EXTENSIONS": (".prepare", "ALLOWED_EXTENSIONS"),
    "MAX_FILE_SIZE_BYTES": (".prepare", "MAX_FILE_SIZE_BYTES"),
    "MAX_FILES_PER_RUN": (".prepare", "MAX_FILES_PER_RUN"),
    "WARNING_FILE_SIZE_BYTES": (".prepare", "WARNING_FILE_SIZE_BYTES"),
    "export_preprocessed_json": (".prepare", "export_preprocessed_json"),
    "prepare_files": (".prepare", "prepare_files"),
    "validate_file": (".prepare", "validate_file"),
}

__all__ = list(_EXPORTS)


def __getattr__(name: str) -> Any:
    if name in _EXPORTS:
        module_name, attr_name = _EXPORTS[name]
        module = import_module(module_name, __name__)
        value = getattr(module, attr_name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
