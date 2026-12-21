# VeriCode – System Architecture

## 1. Overview

VeriCode consists of three main layers:

1. Input and preprocessing.
2. Similarity comparison and parallel execution.
3. Results visualization.

## 2. High-Level Architecture

```text
             C++ Submissions
                    |
                    v
          Python Preprocessing
                    |
          Tokenization and
           Normalization
                    |
                    v
             Token 5-Grams
                    |
                    v
          Comparison Interface
                    |
        +-----------+-----------+
        |           |           |
        v           v           v
    Sequential   OpenMP       MPI
        |           |           |
        +-----------+-----------+
                    |
                    v
             Hybrid Mode
          (MPI + OpenMP)
                    |
                    v
          Similarity Results
                    |
                    v
           Streamlit Dashboard
                    |
                    v
       Reports and Visualization
```

## 3. Main Components

### 3.1 Input Module

Responsibilities:
- Accept C++ submissions.
- Validate source files.
- Assign submission identifiers.
- Organize files for preprocessing.

### 3.2 Preprocessing Module

Responsibilities:
- Read C++ source files.
- Extract tokens using Pygments.
- Remove comments and irrelevant formatting.
- Normalize identifiers.
- Generate token five-grams.
- Preserve original line mappings.

### 3.3 Similarity Engine

Responsibilities:
- Generate unique submission pairs.
- Calculate intersection and union.
- Calculate Jaccard similarity.
- Return structured results.

### 3.4 Sequential Engine

Processes comparison pairs using a single execution flow.

This acts as the baseline for performance evaluation.

### 3.5 OpenMP Engine

Uses multiple threads to process independent comparison pairs.

### 3.6 MPI Engine

Distributes comparison pairs across multiple MPI processes and collects the results.

### 3.7 Hybrid Engine

Combines MPI processes with OpenMP threads inside each process.

### 3.8 Dashboard

Responsibilities:
- Display input information.
- Select available execution modes.
- Show ranked similarity results.
- Display comparison details.
- Export reports.
- Visualize performance measurements.

## 4. Data Flow

1. User supplies C++ files.
2. Python preprocessing reads the files.
3. Source files are tokenized and normalized.
4. Five-grams are generated.
5. Comparison tasks are prepared.
6. The selected execution engine processes the pairs.
7. Similarity scores are collected.
8. Results are passed to the dashboard.
9. Dashboard displays results and performance information.

## 5. Proposed Data Exchange Format

The preprocessing module should produce a documented structure containing:

```json
{
  "submission_id": "S001",
  "file_path": "input/student1.cpp",
  "tokens": ["int", "IDENTIFIER", "=", "NUMBER", ";"],
  "five_grams": [],
  "line_mapping": []
}
```

This is an illustrative interface. The final implementation must agree on the exact representation between Python and C++.

## 6. Integration Requirements

- Every execution mode must use the same normalized input.
- Every mode must use the same similarity formula.
- Comparison pairs must not be duplicated.
- Results must use a common output schema.
- Dashboard performance data must come from actual execution measurements.

## 7. Performance Evaluation

The following measurements will be recorded:

- Dataset size.
- Number of comparison pairs.
- Number of MPI processes.
- Number of OpenMP threads.
- Execution time.
- Speedup.
- Parallel efficiency.

## 8. Architecture Status

This document describes the planned architecture. Components will be marked implemented only after successful development and testing.
