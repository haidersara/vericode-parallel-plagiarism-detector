"""Pygments-based C++ lexical tokenization with original line tracking."""

from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass
from typing import Any

from pygments.lexers import CppLexer
from pygments.token import Comment, Literal, Text, Token


_CPP_LEXER = CppLexer(stripnl=False, ensurenl=False)


@dataclass(frozen=True)
class SourceToken:
    """Single meaningful token extracted from a C++ source file.

    Line numbers are 1-based and match the original source text so downstream
    highlighting (e.g. Streamlit side-by-side viewer) can map back accurately.
    """

    token_type: Any
    value: str
    line: int
    end_line: int


def _build_line_start_offsets(source: str) -> list[int]:
    """Return 0-based character offsets where each 1-based line begins."""
    offsets = [0]
    i = 0
    length = len(source)
    while i < length:
        ch = source[i]
        if ch == "\r":
            if i + 1 < length and source[i + 1] == "\n":
                offsets.append(i + 2)
                i += 2
                continue
            offsets.append(i + 1)
        elif ch == "\n":
            offsets.append(i + 1)
        i += 1
    return offsets


def _offset_to_line(line_starts: list[int], offset: int) -> int:
    """Convert a 0-based character offset into a 1-based line number."""
    return bisect_right(line_starts, offset)


def _should_skip_token(
    token_type: Any,
    value: str,
    *,
    include_preprocessor: bool,
) -> bool:
    """Return True if the token is whitespace, comment, or skipped directive."""
    if not value:
        return True
    if token_type in Text or not value.strip():
        return True
    if token_type in Comment.Preproc or token_type in Comment.PreprocFile:
        return not include_preprocessor
    if token_type in Comment:
        return True
    if token_type is Token.Error and not value.strip():
        return True
    return False


def _string_group(token_type: Any) -> str | None:
    """Group adjacent Pygments string/char fragments into one logical token."""
    if token_type in Literal.String.Char:
        return "char"
    if token_type in Literal.String:
        return "string"
    return None


def tokenize_cpp(
    source: str,
    *,
    include_preprocessor: bool = False,
) -> list[SourceToken]:
    """Tokenize C++ source code using Pygments and keep original line numbers.

    Comments (single-line, multi-line, doc) and irrelevant whitespace are
    removed. Preprocessor directives (``#include``, ``#define``, etc.) are
    removed by default to avoid inflating similarity from boilerplate headers,
    and can be retained by setting ``include_preprocessor=True``.

    Adjacent Pygments fragments that belong to the same string or character
    literal (e.g. ``"``, ``Hello``, ``\\n``, ``"``) are merged into a single
    logical token so literal length does not skew five-gram counts.
    """
    if not source:
        return []

    line_starts = _build_line_start_offsets(source)
    tokens: list[SourceToken] = []

    pending_group: str | None = None
    pending_type: Any = None
    pending_parts: list[str] = []
    pending_start_line = 0
    pending_end_line = 0
    pending_end_offset = -1

    def flush_pending() -> None:
        nonlocal pending_group, pending_type, pending_parts
        nonlocal pending_start_line, pending_end_line, pending_end_offset
        if pending_group is not None:
            tokens.append(
                SourceToken(
                    token_type=pending_type,
                    value="".join(pending_parts),
                    line=pending_start_line,
                    end_line=pending_end_line,
                )
            )
            pending_group = None
            pending_type = None
            pending_parts = []
            pending_start_line = 0
            pending_end_line = 0
            pending_end_offset = -1

    for offset, token_type, value in _CPP_LEXER.get_tokens_unprocessed(source):
        if _should_skip_token(
            token_type,
            value,
            include_preprocessor=include_preprocessor,
        ):
            flush_pending()
            continue

        start_line = _offset_to_line(line_starts, offset)
        end_offset = offset + max(len(value) - 1, 0)
        end_line = _offset_to_line(line_starts, end_offset)

        group = _string_group(token_type)
        if group is not None:
            if pending_group == group and offset == pending_end_offset:
                pending_parts.append(value)
                pending_end_line = end_line
                pending_end_offset = offset + len(value)
            else:
                flush_pending()
                pending_group = group
                pending_type = (
                    Literal.String.Char if group == "char" else Literal.String
                )
                pending_parts = [value]
                pending_start_line = start_line
                pending_end_line = end_line
                pending_end_offset = offset + len(value)
            continue

        flush_pending()
        tokens.append(
            SourceToken(
                token_type=token_type,
                value=value,
                line=start_line,
                end_line=end_line,
            )
        )

    flush_pending()
    return tokens
