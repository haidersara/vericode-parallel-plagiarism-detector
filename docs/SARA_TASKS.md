# VERICODE – INDIVIDUAL WORK PLAN

## Member 3: Sara

**Assigned Module:** Similarity Scoring and OpenMP

**Project:** Parallel Plagiarism Detection System

**Primary Responsibility:** Develop the similarity algorithm and implement shared-memory parallel comparison.

---

## 1. Module Objective

Implement token-based similarity detection using Jaccard similarity and parallelize comparison tasks using OpenMP.

The sequential and OpenMP implementations must return equivalent results.

## 2. Assigned Tasks

### Phase A – Algorithm Understanding

- Understand token five-grams.
- Understand set intersection and union.
- Study Jaccard similarity.
- Define a consistent scoring representation.
- Coordinate input and output formats with Ramsha and Ismail.

### Phase B – Sequential Implementation

- Accept prepared token five-grams.
- Generate unique submission comparison pairs.
- Calculate intersection between two five-gram sets.
- Calculate union between two five-gram sets.
- Calculate similarity percentage.
- Handle empty sets safely.
- Return structured comparison results.

Formula:

J(A,B) = |A ∩ B| / |A ∪ B| × 100

If both sets are empty, define and document a safe result rather than dividing by zero.

### Phase C – OpenMP Implementation

- Identify independent comparison tasks.
- Parallelize pair comparisons using OpenMP.
- Use appropriate scheduling.
- Avoid shared-memory race conditions.
- Test multiple thread counts.
- Ensure results are collected correctly.

### Phase D – Performance Evaluation

- Measure sequential execution time.
- Measure OpenMP execution time.
- Test one, two and four threads where available.
- Calculate speedup.
- Calculate parallel efficiency.
- Compare execution times.

Speedup:

Speedup = Sequential Time / Parallel Time

Efficiency:

Efficiency = Speedup / Number of Threads

### Phase E – Testing

- Test identical submissions.
- Test different submissions.
- Test partially similar submissions.
- Test empty sets.
- Test small datasets.
- Compare sequential and OpenMP outputs.

## 3. Files to Create

```text
src/
├── comparison.cpp
└── comparison.h

tests/
└── test_scoring.py

docs/
└── SARA_TASKS.md
```

Coordinate whether tests will use Python bindings or a separate C++ test executable.

## 4. Expected Output

Every comparison should return:

- Submission A ID.
- Submission B ID.
- Intersection count.
- Union count.
- Similarity percentage.

The output must be compatible with the MPI engine and Streamlit dashboard.

## 5. Testing Requirements

- [ ] Jaccard calculation is correct.
- [ ] Identical token sets return 100%.
- [ ] Disjoint non-empty sets return 0%.
- [ ] Empty-set cases are handled.
- [ ] Sequential execution works.
- [ ] OpenMP execution works.
- [ ] Different thread counts work.
- [ ] Sequential and OpenMP scores match.
- [ ] No race conditions occur.

## 6. GitHub Working Procedure

1. Clone the repository.
2. Create branch `feature/scoring-openmp`.
3. Implement sequential scoring first.
4. Add automated tests.
5. Implement OpenMP.
6. Benchmark the implementations.
7. Commit and push changes.
8. Open a pull request.

Example commits:

```text
Implement Jaccard similarity
Add sequential comparison engine
Implement OpenMP parallelization
Test multiple thread counts
Add performance measurements
```

## 7. Coordination With Other Members

- Ramsha: Agree on the five-gram data structure.
- Ismail: Provide a reusable scoring function for MPI processes.
- Khadijah: Provide consistent comparison output for dashboard visualization.

## 8. Completion Criteria

- Correct Jaccard similarity.
- Working sequential comparison.
- Working OpenMP implementation.
- Matching results across execution modes.
- Performance measurements documented.
- Tests passing.
- Successful GitHub integration.

## 9. Daily Progress Report

| Day | Work Completed | Status |
|---|---|---|
| Day 1 | Understand and define algorithm | Pending |
| Day 2 | Sequential scoring | Pending |
| Day 3 | Comparison pair generation | Pending |
| Day 4 | OpenMP implementation | Pending |
| Day 5 | Benchmarking and testing | Pending |

## 10. Final Deliverables

- C++ scoring implementation.
- OpenMP implementation.
- Automated tests.
- Performance measurements.
- Algorithm documentation.
- GitHub commits and pull request.
- Short explanation for the final presentation.
