
# VERICODE – INDIVIDUAL WORK REPORT

## Member 3: Sara

**Assigned Module:** Similarity Scoring and OpenMP

**Primary Responsibility:** Development of the Jaccard similarity algorithm and shared-memory parallel comparison using OpenMP.

**Branch:** `feature/scoring-openmp`

---

## 1. Module Objective

The objective of this module is to implement token five-gram based Jaccard similarity and parallelize submission comparisons using OpenMP.

Both sequential and parallel implementations must produce equivalent comparison results.

---

## 2. Implementation Details

### Phase A – Algorithm Understanding

**Status: Completed**

- Studied token five-grams.
- Understood set intersection and union.
- Implemented Jaccard similarity.
- Used unordered sets to maintain unique five-grams.
- Defined structured submission and comparison result representations.

### Phase B – Sequential Implementation

**Status: Completed**

Implemented in:

- `src/comparison.h`
- `src/comparison.cpp`

Implemented functionality:

- Accept prepared five-gram sets.
- Generate every unique submission pair.
- Calculate intersection count.
- Calculate union count.
- Calculate Jaccard similarity percentage.
- Handle empty sets safely.
- Store structured comparison results.
- Verify the expected pair count using N(N-1)/2.

Formula:

J(A,B) = |A ∩ B| / |A ∪ B| × 100

Empty-set handling:

- Both sets empty: 0% similarity and manual review flag.
- One set empty: 0% similarity.
- Non-empty sets: normal Jaccard calculation.

### Phase C – OpenMP Implementation

**Status: Completed**

Implemented OpenMP parallel comparison.

Features:

- Independent comparison tasks.
- Static scheduling.
- Dynamic scheduling.
- Configurable thread count.
- Support for 1, 2 and 4 threads.
- Separate result positions for parallel iterations.
- Avoidance of shared result-writing conflicts.
- Consistent output ordering.

Sequential and OpenMP implementations were tested for equivalent results.

### Phase D – Comparison Result Preparation

**Status: Implemented; integration pending**

Each comparison result contains:

- Submission A ID.
- Submission B ID.
- Intersection count.
- Union count.
- Similarity percentage.
- Review-required flag.
- Matching five-gram strings.

The result structure is reusable by other project modules.

Further coordination is required for:

- Five-gram line and position mappings.
- Dashboard highlighting integration.
- MPI integration.
- Similarity threshold filtering.

### Phase E – Performance Evaluation

**Status: Completed – Initial benchmark measurements**

Benchmark implemented in:

`benchmarks/benchmark.cpp`

Dataset:

- 150 submissions.
- 500 generated five-grams per submission before set insertion.
- 11,175 unique comparison pairs.
- Five benchmark repetitions.
- Median execution time used.

Actual benchmark measurements:

| Execution Mode | Threads | Median Time (seconds) | Speedup | Efficiency |
|---|---:|---:|---:|---:|
| Sequential | 1 | 1.386529 | 1.000000x | 100% |
| OpenMP | 1 | 1.426375 | 0.972065x | 97.21% |
| OpenMP | 2 | 0.627751 | 2.208726x | 110.44% |
| OpenMP | 4 | 0.338887 | 4.091416x | 102.29% |

Speedup formula:

Speedup = Sequential Time / Parallel Time

Parallel efficiency formula:

Efficiency = Speedup / Number of Threads

Note: Efficiency values above 100% were observed in the measurements. These should be treated cautiously because of benchmarking variability and system effects. Further repeated measurements on a controlled environment are recommended.

Benchmark output is stored in:

`benchmarks/results.csv`

### Phase F – Testing

**Status: Implemented tests and initial validation completed**

Testing includes:

- Identical five-gram sets.
- Different five-gram sets.
- Partially similar sets.
- Empty-set handling.
- Duplicate five-gram elimination through unordered sets.
- Unique comparison pair generation.
- Sequential comparison.
- OpenMP comparison.
- Multiple thread counts.
- Static scheduling.
- Dynamic scheduling.
- Sequential and parallel result equivalence.

Test files:

- `tests/test_comparison.cpp`
- `tests/test_openmp.cpp`

---

## 3. Files Created

```text
src/
├── comparison.cpp
└── comparison.h

tests/
├── test_comparison.cpp
└── test_openmp.cpp

benchmarks/
├── benchmark.cpp
└── results.csv

docs/
└── SARA_TASKS.md
```

---

## 4. Expected Comparison Output

Every comparison returns:

- Submission A identifier.
- Submission B identifier.
- Intersection count.
- Union count.
- Similarity percentage.
- Review-required status.
- Matching five-gram information.

---

## 5. Testing Results

| Test | Result |
|---|---|
| Identical sets | Passed |
| Different sets | Passed |
| Partial similarity | Passed |
| Empty sets | Passed |
| Unique pair generation | Passed |
| Expected pair count | Passed |
| OpenMP with 1 thread | Passed |
| OpenMP with 2 threads | Passed |
| OpenMP with 4 threads | Passed |
| Static scheduling | Passed |
| Dynamic scheduling | Passed |
| Sequential/OpenMP equivalence | Passed |

The scheduling tests generated 28 unique pairs for 8 submissions, matching the expected formula:

8(8-1)/2 = 28

---

## 6. GitHub Working Procedure

Current development branch:

`feature/scoring-openmp`

Completed:

- Repository cloned.
- Feature branch created.
- Scoring implementation developed.
- OpenMP implementation developed.
- Automated tests created.
- Benchmarking implemented.
- Local tests executed successfully.

Pending:

- Final documentation commit.
- Push feature branch.
- Open Pull Request.
- Team review.
- Merge into main after approval.

---

## 7. Coordination With Other Members

### Ramsha – Preprocessing

Coordinate the five-gram representation and submission input format. Confirm line and position mapping requirements.

### Ismail – MPI

Provide the reusable Jaccard scoring function and comparison result structure for MPI integration.

### Khadijah – Dashboard

Provide structured comparison results and similarity percentages for dashboard visualization and threshold filtering.

---

## 8. Completion Criteria

| Requirement | Status |
|---|---|
| Correct Jaccard calculation | Completed |
| Sequential comparison | Completed |
| OpenMP implementation | Completed |
| Static and dynamic scheduling | Completed |
| Multiple thread testing | Completed |
| Sequential/parallel equivalence | Completed |
| Unique comparison pairs | Completed |
| Performance measurements | Completed |
| Documentation | In progress |
| Team integration | Pending |
| GitHub Pull Request | Pending |

---

## 9. Daily Progress Report

| Day | Work Completed | Status |
|---|---|---|
| Day 1 | Algorithm understanding and data structures | Completed |
| Day 2 | Sequential Jaccard scoring | Completed |
| Day 3 | Unique comparison pair generation and testing | Completed |
| Day 4 | OpenMP implementation and scheduling tests | Completed |
| Day 5 | Performance benchmarking and documentation | Completed / Final review pending |

---

## 10. Final Deliverables

- C++ Jaccard similarity implementation.
- Sequential comparison implementation.
- OpenMP parallel comparison implementation.
- Static and dynamic scheduling support.
- Automated C++ tests.
- Performance benchmarking program.
- Benchmark results CSV.
- Technical documentation.
- GitHub commits and Pull Request (pending).
