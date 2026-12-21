# VeriCode – Similarity Detection Algorithm

## 1. Introduction

VeriCode uses token-based similarity detection to compare C++ programming submissions.

Instead of comparing raw text characters, the system compares normalized programming-token sequences.

## 2. Preprocessing

For each C++ submission:

1. Read the source file.
2. Tokenize using the C++ lexer.
3. Remove comments and irrelevant whitespace.
4. Normalize identifiers consistently.
5. Preserve token order.
6. Generate consecutive token five-grams.

## 3. Identifier Normalization

Example:

Original code:

```cpp
int total = 10;
total = total + 5;
```

Another submission:

```cpp
int result = 10;
result = result + 5;
```

After identifier normalization:

```text
int IDENTIFIER = NUMBER ;
IDENTIFIER = IDENTIFIER + NUMBER ;
```

This reduces the impact of simple variable renaming.

Normalization rules must be consistent across all submissions.

## 4. Five-Gram Generation

A five-gram is a consecutive group of five tokens.

Example token sequence:

```text
int x = 10 ; return x ;
```

Five-grams:

```text
1. int x = 10 ;
2. x = 10 ; return
3. = 10 ; return x
4. 10 ; return x ;
```

The implementation should handle files containing fewer than five tokens.

## 5. Jaccard Similarity

The system calculates similarity using the Jaccard coefficient.

Formula:

J(A,B) = |A ∩ B| / |A ∪ B| × 100

Where:

- A = unique five-grams of submission A.
- B = unique five-grams of submission B.
- Intersection = five-grams shared by both submissions.
- Union = all distinct five-grams from both submissions.

## 6. Example Calculation

Suppose:

```text
A = {a, b, c, d}
B = {b, c, d, e}
```

Intersection:

```text
{b, c, d} = 3
```

Union:

```text
{a, b, c, d, e} = 5
```

Similarity:

```text
(3 / 5) × 100 = 60%
```

## 7. Comparison Pair Generation

For N submissions, compare every unique pair.

Number of pairs:

N × (N - 1) / 2

For example, with four submissions:

```text
S1 vs S2
S1 vs S3
S1 vs S4
S2 vs S3
S2 vs S4
S3 vs S4
```

Each pair must be processed exactly once.

## 8. Parallelization Strategy

### Sequential

Process pairs one by one.

### OpenMP

Divide independent comparison pairs among multiple threads.

### MPI

Distribute comparison pairs among MPI processes.

### Hybrid

Distribute work among MPI processes and further parallelize each process using OpenMP.

## 9. Edge Cases

- Both five-gram sets empty: define similarity as 100% by convention for identical empty representations, and clearly flag empty input as not meaningfully comparable.
- Only one set empty: similarity is 0%.
- Identical non-empty sets: similarity is 100%.
- Disjoint non-empty sets: similarity is 0%.
- Duplicate five-grams: use unique sets for Jaccard calculation.

## 10. Algorithm Validation

All execution modes must produce the same scores for the same inputs.

The implementation should be tested against manually calculated examples.

## 11. Limitations

Token-based similarity may not detect every form of plagiarism. Substantial code restructuring, algorithmic rewriting and other transformations can affect the scores.

A high similarity score is an indicator for further review, not conclusive evidence of plagiarism.
