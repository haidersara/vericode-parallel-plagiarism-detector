# VeriCode – Project Proposal

## 1. Project Title

VeriCode – Parallel Plagiarism Detection System

## 2. Introduction

Academic programming assignments can contain similar or copied source code. Manually checking large numbers of submissions is time-consuming.

VeriCode is a proposed system that identifies similarities between C++ programming assignments using token-based analysis and parallel computing.

The system will compare programming submissions and display similarity scores through an interactive dashboard.

## 3. Problem Statement

Traditional manual plagiarism checking becomes difficult when many programming submissions need to be evaluated.

Differences in variable names, comments and formatting can also make direct source-code comparison unreliable.

There is a need for a system that:
- Automatically compares multiple submissions.
- Detects structural similarities in source code.
- Reduces the impact of superficial formatting differences.
- Uses parallel processing to improve comparison performance.
- Displays understandable results.

## 4. Proposed Solution

VeriCode will process C++ source files using Python preprocessing and a C++ comparison engine.

The system will provide four execution modes:

1. Sequential execution.
2. OpenMP parallel execution.
3. MPI distributed execution.
4. Hybrid MPI + OpenMP execution.

An interactive Streamlit dashboard will present the comparison results.

## 5. Project Objectives

- Develop an automated C++ assignment similarity detector.
- Implement token-based preprocessing.
- Generate token five-grams.
- Calculate Jaccard similarity.
- Implement sequential and parallel comparisons.
- Evaluate OpenMP and MPI performance.
- Integrate a hybrid execution mode.
- Visualize similarity results.
- Compare execution times and speedup.

## 6. Proposed Technologies

| Technology | Application |
|---|---|
| C++17 | Comparison engine |
| Python 3 | Preprocessing and integration |
| Pygments | C++ lexical tokenization |
| OpenMP | Shared-memory parallelism |
| MPI | Distributed-memory parallelism |
| Streamlit | Dashboard |
| GitHub | Collaboration and version control |

## 7. Proposed Methodology

### Phase 1: Input Collection
Collect C++ programming submissions.

### Phase 2: Preprocessing
Tokenize source code, normalize identifiers and remove comments and irrelevant whitespace.

### Phase 3: Feature Generation
Generate consecutive token five-grams.

### Phase 4: Similarity Calculation
Calculate Jaccard similarity between submission pairs.

### Phase 5: Parallel Processing
Execute comparisons using OpenMP, MPI and hybrid approaches.

### Phase 6: Visualization
Display ranked similarity results and performance measurements.

### Phase 7: Evaluation
Validate correctness and compare execution performance.

## 8. Scope

The initial project focuses on C++ source-code submissions.

The system will identify token-based similarities. It is intended as an academic similarity-analysis aid, not a definitive proof of plagiarism.

## 9. Expected Outcomes

- Functional source-code preprocessing.
- Correct similarity calculation.
- Sequential comparison engine.
- OpenMP implementation.
- MPI implementation.
- Hybrid execution mode.
- Interactive dashboard.
- Performance comparison report.

## 10. Team Responsibilities

| Member | Responsibility |
|---|---|
| Ismail | MPI and integration |
| Ramsha | Python preprocessing |
| Sara | Similarity algorithm and OpenMP |
| Khadijah | Dashboard and validation |

## 11. Project Evaluation

The project will be evaluated based on:

- Correctness of similarity scores.
- Accuracy of preprocessing.
- Successful parallel execution.
- Consistency across execution modes.
- Execution-time measurements.
- Dashboard functionality.
- Documentation and presentation quality.

## 12. Conclusion

VeriCode aims to demonstrate how parallel and distributed computing techniques can be applied to automated programming-assignment similarity detection.
