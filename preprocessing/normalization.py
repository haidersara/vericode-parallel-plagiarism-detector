"""Consistent token normalization and five-gram generation for VeriCode."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import dataclass

from pygments.token import Keyword, Literal, Name, Operator, Punctuation

from .tokenization import SourceToken


IDENTIFIER_TOKEN = "IDENTIFIER"
NUMBER_TOKEN = "NUMBER"
STRING_TOKEN = "STRING"
CHAR_TOKEN = "CHAR"
DEFAULT_FIVE_GRAM_SIZE = 5

# Fixed, documented set of unmistakable C++ entry/standard-library names that
# are preserved instead of replaced with IDENTIFIER. Common variable names
# (such as count, size, min, max, find, end) are intentionally excluded so user
# variable renaming is still normalized consistently.
PRESERVED_LIBRARY_NAMES: frozenset[str] = frozenset(
    {
        "main",
        "std",
        "cout",
        "cin",
        "cerr",
        "clog",
        "endl",
        "string",
        "wstring",
        "vector",
        "unordered_map",
        "unordered_set",
        "stringstream",
        "ifstream",
        "ofstream",
        "printf",
        "scanf",
        "nullptr",
        "true",
        "false",
    }
)


@dataclass(frozen=True)
class FiveGram:
    """Consecutive window of normalized tokens with original line coverage."""

    tokens: tuple[str, ...]
    start_index: int
    lines: tuple[int, ...]

    @property
    def text(self) -> str:
        """Space-joined representation suitable for C++ unordered_set lookup."""
        return " ".join(self.tokens)


@dataclass(frozen=True)
class NormalizedSubmission:
    """Normalized tokens, line mappings, and five-grams for one submission."""

    tokens: list[str]
    line_mapping: list[int]
    five_grams: list[FiveGram]
    unique_five_grams: list[str]
    review_required: bool
    flags: list[str]


def normalize_token(
    token: SourceToken,
    *,
    preserved_names: frozenset[str] = PRESERVED_LIBRARY_NAMES,
) -> str:
    """Map one raw C++ ``SourceToken`` to its normalized token string.

    Rules (documented in ``docs/NORMALIZATION_RULES.md``):
    - Keywords, operators, punctuation, and built-in names are preserved.
    - Numeric literals become ``NUMBER``.
    - Character literals become ``CHAR``.
    - String literals become ``STRING``.
    - Preserved library/entry names remain unchanged.
    - All other identifiers become ``IDENTIFIER``.
    """
    token_type = token.token_type
    value = token.value

    if token_type in Keyword or token_type in Operator or token_type in Punctuation:
        return value

    if token_type in Literal.Number:
        return NUMBER_TOKEN

    if token_type in Literal.String.Char:
        return CHAR_TOKEN

    if token_type in Literal.String:
        return STRING_TOKEN

    if token_type in Name.Builtin:
        return value

    if token_type in Name:
        if value in preserved_names:
            return value
        return IDENTIFIER_TOKEN

    return value


def normalize_tokens(
    source_tokens: Sequence[SourceToken],
    *,
    preserved_names: frozenset[str] = PRESERVED_LIBRARY_NAMES,
) -> tuple[list[str], list[int]]:
    """Normalize a token stream while preserving token order and 1-based lines."""
    normalized: list[str] = []
    line_mapping: list[int] = []

    for token in source_tokens:
        normalized.append(normalize_token(token, preserved_names=preserved_names))
        line_mapping.append(token.line)

    return normalized, line_mapping


def generate_five_grams(
    tokens: Sequence[str],
    line_mapping: Sequence[int],
    *,
    n: int = DEFAULT_FIVE_GRAM_SIZE,
) -> list[FiveGram]:
    """Generate consecutive token n-grams (default: 5-grams).

    Returns an empty list if there are fewer than ``n`` tokens.
    """
    if n <= 0:
        raise ValueError("n-gram size must be a positive integer.")
    if len(tokens) != len(line_mapping):
        raise ValueError("tokens and line_mapping must have the same length.")
    if len(tokens) < n:
        return []

    grams: list[FiveGram] = []
    last_start = len(tokens) - n + 1
    for i in range(last_start):
        window_tokens = tuple(tokens[i : i + n])
        window_lines = tuple(sorted(set(line_mapping[i : i + n])))
        grams.append(
            FiveGram(
                tokens=window_tokens,
                start_index=i,
                lines=window_lines,
            )
        )
    return grams


def normalize_and_build_five_grams(
    source_tokens: Sequence[SourceToken],
    *,
    n: int = DEFAULT_FIVE_GRAM_SIZE,
    preserved_names: frozenset[str] = PRESERVED_LIBRARY_NAMES,
) -> NormalizedSubmission:
    """Normalize tokens, generate five-grams, and flag short submissions."""
    tokens, line_mapping = normalize_tokens(
        source_tokens,
        preserved_names=preserved_names,
    )
    five_grams = generate_five_grams(tokens, line_mapping, n=n)

    unique_five_grams = list(dict.fromkeys(gram.text for gram in five_grams))
    flags: list[str] = []
    review_required = False

    if not tokens:
        flags.append("no_tokens")
        review_required = True
    elif len(tokens) < n:
        flags.append("fewer_than_five_tokens")
        review_required = True

    return NormalizedSubmission(
        tokens=tokens,
        line_mapping=line_mapping,
        five_grams=five_grams,
        unique_five_grams=unique_five_grams,
        review_required=review_required,
        flags=flags,
    )


def resolve_matched_lines(
    five_grams: Sequence[Sequence[str]],
    five_gram_lines: Sequence[Sequence[int]],
    matching_five_grams: Iterable[str],
) -> list[int]:
    """Convert matched five-gram strings into sorted 1-based source line numbers.

    This bridges Sara's ``ComparisonResult.matchingFiveGrams`` output to
    Khadijah's ``code_viewer.normalize_matched_lines`` highlighting contract.
    """
    matched_set = set(matching_five_grams)
    if not matched_set:
        return []

    lines: set[int] = set()
    for gram_tokens, gram_lines in zip(five_grams, five_gram_lines, strict=True):
        if " ".join(gram_tokens) in matched_set:
            lines.update(gram_lines)
    return sorted(lines)
