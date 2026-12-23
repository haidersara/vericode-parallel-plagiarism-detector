
# Beaconhouse National University

13 Km Niazbeg Raiwind Road, Beacon House Society, Lahore, Pakistan

# VeriCode
## Parallel Plagiarism Detection System

**By**

| Team Member | Registration Number |
|---|---|
| Khadijah Zahoor | F2023-956 |
| Muhammad Ismail Rana | F2023-551 |
| Ramsha Naveed | F2023-026 |
| Sara Haider | F2023-744 |

**Instructor:** Noreen Khalid

**School of Computer & IT (SCIT)**

**Bachelor of Science in Computer Science (2023–2027)**

---

# 1. Project Title

VeriCode – Parallel Plagiarism Detection System

# 2. Introduction

Academic programming assignments can contain similar or copied source code. Manually checking large numbers of submissions is time-consuming.

VeriCode is a proposed system that identifies similarities between C++ programming assignments using token-based analysis and parallel computing.

The system will compare programming submissions and display similarity scores through an interactive dashboard.

# 3. Problem Statement

Traditional manual plagiarism checking becomes difficult when many programming submissions need to be evaluated.

Differences in variable names, comments and formatting can also make direct source-code comparison unreliable.

There is a need for a system that:

- Automatically compares multiple submissions.
- Detects structural similarities in source code.
- Reduces the impact of superficial formatting differences.
- Uses parallel processing to improve comparison performance.
- Displays understandable results.

# 4. Proposed Solution

VeriCode will process C++ source files using Python preprocessing and a C++ comparison engine.

The system will provide four execution modes:

1. Sequential execution.
2. OpenMP parallel execution.
3. MPI distributed execution.
4. Hybrid MPI + OpenMP execution.

An interactive Streamlit dashboard will present the comparison results.

Processing flow:

C++ files → validation → tokenization → normalization → five-grams → pairwise Jaccard comparison (selected execution mode) → ranked results, highlighted code and CSV report.

# 5. Project Objectives

- Develop an automated C++ assignment similarity detector.
- Implement token-based preprocessing.
- Generate token five-grams.
- Calculate Jaccard similarity.
- Implement sequential and parallel comparisons.
- Evaluate OpenMP and MPI performance.
- Integrate a hybrid execution mode.
- Visualize similarity results.
- Compare execution times and speedup.

# 6. Proposed Technologies

| Technology | Application |
|---|---|
| C++17 | Comparison engine |
| Python 3 | Preprocessing and integration |
| Pygments | C++ lexical tokenization |
| OpenMP | Shared-memory parallelism |
| MPI | Distributed-memory parallelism |
| Streamlit | Dashboard |
| GitHub | Collaboration and version control |

# 7. Proposed Methodology

## Phase 1: Input Collection

Collect C++ programming submissions.

## Phase 2: Preprocessing

Tokenize source code, normalize identifiers and remove comments and irrelevant whitespace.

## Phase 3: Feature Generation

Generate consecutive token five-grams.

## Phase 4: Similarity Calculation

Calculate Jaccard similarity between submission pairs.

## Phase 5: Parallel Processing

Execute comparisons using OpenMP, MPI and hybrid approaches.

## Phase 6: Visualization

Display ranked similarity results and performance measurements.

## Phase 7: Evaluation

Validate correctness and compare execution performance.

## 7.1 Preprocessing Rules

- Accept and validate C++ files; assign each submission a unique ID; report empty, oversized or unreadable files without stopping the batch.
- Tokenize with the Pygments C++ lexer; remove comments and whitespace; keep token order and original line numbers.
- Replace user-defined identifiers consistently; keep keywords and operators. The policy for literals and library names will be fixed and documented before testing.
- A file with fewer than five tokens produces no five-grams and is flagged for manual review.
- All execution modes use the same preprocessed data.

## 7.2 Similarity Measure

Similarity (%) = |A ∩ B| / |A ∪ B| × 100, where A and B are the sets of five-grams of two submissions. If both sets are empty, the score is reported as 0 and flagged. For N submissions there are N(N−1)/2 pairs.

# 8. Scope

The initial project focuses on C++ source-code submissions.

The system will identify token-based similarities. It is intended as an academic similarity-analysis aid, not a definitive proof of plagiarism.

## 8.1 Input Limits (Proposed)

| Item | Limit |
|---|---|
| File type | .cpp |
| Maximum size per file | 1 MB (1,048,576 bytes) |
| Warning threshold | Above 100 KB |
| Maximum files per run | 500 |
| Minimum content | At least five tokens for a score |

A 1 MB limit leaves a wide margin for student assignments, which are expected to be well under 100 KB. In a baseline test, tokenizing and building five-grams took about 0.36 s for a 100 KB file, 6 s for 1 MB and 27 s for 5 MB. Streamlit’s default upload limit is 200 MB, so VeriCode must enforce its own limit. These limits are to be confirmed by the team and tested.

# 9. Project Outcomes

- Functional source-code preprocessing.
- Correct similarity calculation.
- Sequential comparison engine.
- OpenMP implementation.
- MPI implementation.
- Hybrid execution mode.
- Interactive dashboard.
- Performance comparison report.

On completion, a user will be able to upload a batch of C++ submissions, choose an execution mode and receive:

- A ranked list of all submission pairs with similarity percentage, shared five-gram count and union count.
- A configurable threshold and filters to shortlist pairs for review.
- A side-by-side code view with matching sections highlighted.
- A downloadable CSV report.
- Charts of measured execution time, speedup and efficiency, with thread and process counts.

The results support an instructor’s judgement; a high score is not by itself proof of plagiarism.

# 10. Comparative Analysis of Execution Modes

| Aspect | Sequential | OpenMP | MPI | Hybrid |
|---|---|---|---|---|
| Parallel unit | None | Threads | Processes | Processes and threads |
| Memory | Single process | Shared | Distributed | Both |
| Runs across machines | No | No | Yes | Yes |
| Main overhead | None | Thread scheduling | Startup, data transfer | Both kinds |
| Complexity | Low | Low to medium | Medium to high | High |
| Best suited to | Baseline, small batches | One multi-core PC | Several nodes | Large batches on several multi-core nodes |

Sequential mode is the correctness reference. All modes must return identical scores and the same N(N−1)/2 pairs. On a single machine OpenMP is expected to be fastest; MPI and hybrid justify their overhead mainly for large workloads or multiple nodes.

# 11. Execution Time Analysis

**Status: VeriCode is not yet implemented.** Only the sequential comparison and tokenization figures come from a small baseline test (one 2.8 GHz Xeon core, synthetic data, about 1,000 unique five-grams per file, about 10 KB per file). All parallel figures are projections.

## 11.1 Comparison Stage Only (seconds)

| Mode | 50 files | 100 files | 500 files | 1000 files |
|---|---:|---:|---:|---:|
| Sequential (1) | 0.012 | 0.049 | 1.28 | 5.25 |
| OpenMP (4 threads) | 0.004 | 0.014 | 0.376 | 1.54 |
| MPI (4 processes) | 0.304 | 0.315 | 0.700 | 1.94 |
| Hybrid (2 × 2) | 0.304 | 0.315 | 0.690 | 1.90 |
| Hybrid (2 × 4, 8 cores) | 0.302 | 0.308 | 0.513 | 1.18 |

## 11.2 Including Preprocessing (seconds)

| Mode | 50 files | 100 files | 500 files | 1000 files |
|---|---:|---:|---:|---:|
| Sequential (1) | 2.2 | 4.4 | 23.3 | 49.2 |
| OpenMP (4 threads) | 2.2 | 4.4 | 22.4 | 45.5 |
| MPI (4 processes) | 2.5 | 4.7 | 22.7 | 45.9 |
| Hybrid (2 × 2) | 2.5 | 4.7 | 22.7 | 45.9 |
| Hybrid (2 × 4, 8 cores) | 2.5 | 4.7 | 22.5 | 45.2 |

Projection assumptions: parallel efficiency of 85% (OpenMP), 80% (MPI), 82% (hybrid 2 × 2) and 75% (hybrid 2 × 4), plus 0.3 s startup for MPI and hybrid. Network delay between machines is not included.

Key finding: with sequential Python preprocessing, preprocessing dominates the total time, so faster comparison barely changes end-to-end time. At 1,000 files (a stress case above the proposed run limit), OpenMP speeds up comparison about 3.4 times but the whole run only about 1.1 times. Parallel preprocessing or caching of processed files is a recommended enhancement.

# 12. Team Responsibilities

| Member | Responsibility |
|---|---|
| Ismail | MPI and integration |
| Ramsha | Python preprocessing |
| Sara | Similarity algorithm and OpenMP |
| Khadijah | Dashboard and validation |

# 13. Project Evaluation

The project will be evaluated based on:

- Correctness of similarity scores.
- Accuracy of preprocessing.
- Successful parallel execution.
- Consistency across execution modes.
- Execution-time measurements.
- Dashboard functionality.
- Documentation and presentation quality.

## 13.1 Test Cases

- Different formatting, comments and variable names give the expected normalized tokens.
- Empty, invalid, oversized and very short files are handled safely.
- Uneven workloads and different thread and process counts give no missing or duplicate pairs.
- Parallel scores match sequential scores.
- Threshold filtering, highlighting and CSV export work correctly.

# 14. Conclusion

VeriCode aims to demonstrate how parallel and distributed computing techniques can be applied to automated programming-assignment similarity detection.
