# VeriCode – Parallel Plagiarism Detection System

**A Parallel Computing-Based C++ Assignment Similarity Detection System**

## Project Overview

VeriCode is a parallel plagiarism detection system designed to identify similarities between C++ programming assignment submissions.

The system analyzes source code, extracts meaningful tokens, normalizes code representations and compares submissions using a similarity detection algorithm.

It uses parallel computing techniques to improve the performance of comparing multiple programming submissions.

## Objectives

- Detect similarities between C++ source code submissions.
- Reduce the impact of variable naming and formatting differences.
- Implement sequential and parallel comparison approaches.
- Utilize OpenMP and MPI for parallel processing.
- Compare the performance of different execution modes.
- Provide an interactive dashboard for viewing similarity results.

## Technologies Used

| Technology | Purpose |
|---|---|
| C++17 | Core comparison engine |
| Python | Preprocessing and integration |
| Pygments | C++ tokenization |
| OpenMP | Shared-memory parallelism |
| MPI | Distributed-memory parallelism |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control and collaboration |

## System Execution Modes

VeriCode will support four execution modes:

1. **Sequential:** Performs comparisons using a single execution flow.
2. **OpenMP:** Uses multiple threads to parallelize comparisons.
3. **MPI:** Distributes comparison tasks among multiple processes.
4. **Hybrid:** Combines MPI and OpenMP parallelism.

## Similarity Detection Method

The proposed system uses token-based comparison.

1. Read C++ source files.
2. Extract meaningful programming tokens.
3. Normalize identifiers and remove irrelevant formatting differences.
4. Generate token five-grams.
5. Calculate Jaccard similarity between submissions.
6. Rank the results according to similarity percentage.

### Jaccard Similarity

The similarity score is calculated using:

`J(A,B) = |A ∩ B| / |A ∪ B| × 100`

Where:
- A represents the token five-grams of the first submission.
- B represents the token five-grams of the second submission.
- Intersection represents shared token groups.
- Union represents all unique token groups.

## Project Architecture

The system consists of three main components:

- **Preprocessing Module:** Reads, tokenizes and normalizes C++ source files.
- **Parallel Comparison Engine:** Performs similarity calculations using sequential, OpenMP, MPI and hybrid execution.
- **User Interface:** Displays ranked similarity results, code comparisons and performance information.

## Team Members and Responsibilities

| Member | Primary Responsibility |
|---|---|
| Ismail | MPI implementation and integration |
| Ramsha | Python preprocessing and tokenization |
| Sara | Similarity algorithm and OpenMP |
| Khadijah | Streamlit dashboard and validation |

## Project Repository Structure

```text
vericode-parallel-plagiarism-detector/
│
├── README.md
├── PROJECT_PROPOSAL.md
├── CONTRIBUTING.md
├── requirements.txt
│
├── docs/
│   ├── TEAM_ROLES.md
│   ├── SYSTEM_ARCHITECTURE.md
│   ├── ALGORITHM.md
│   ├── TESTING.md
│   ├── MEETING_PROGRESS.md
│   ├── ISMAIL_TASKS.md
│   ├── RAMSHA_TASKS.md
│   ├── SARA_TASKS.md
│   └── KHADIJAH_TASKS.md
│
├── src/
├── preprocessing/
├── app/
├── input/
├── tests/
├── results/
└── presentation/
```

## Expected Outcomes

- Detection of similar C++ programming submissions.
- Correct similarity calculations.
- Functional parallel execution modes.
- Performance comparison between execution modes.
- Interactive similarity visualization.
- Exportable comparison reports.

## Project Status

**Currently in Development**

The project is being developed in stages, starting with repository setup, preprocessing and the initial sequential comparison prototype, followed by parallel implementation and integration.

## Academic Project

Developed as a Parallel and Distributed Computing project.

**Project Name:** VeriCode – Parallel Plagiarism Detection System

**Team Size:** 4 Members

**Language:** C++17 and Python
