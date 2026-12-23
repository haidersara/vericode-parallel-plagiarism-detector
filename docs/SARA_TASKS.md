
# VERICODE – INDIVIDUAL WORK PLAN

## Member 3: Sara

**Assigned Module:** Similarity Scoring and OpenMP

**Primary Responsibility:** Develop the similarity algorithm and implement shared-memory parallel comparison.

## 1. Module Objective

Implement token five-gram based Jaccard similarity and parallelize comparison tasks using OpenMP.

The sequential and OpenMP implementations must return equivalent results.

## 2. Assigned Tasks

### Phase A – Algorithm Understanding
- Understand token five-grams.
- Understand set intersection and union.
- Study Jaccard similarity.
- Define a consistent scoring representation.
- Coordinate input and output formats with Ramsha, Ismail and Khadijah.

### Phase B – Sequential Implementation
- Accept prepared token five-grams.
- Generate all unique submission comparison pairs.
- Calculate intersection between two five-gram sets.
- Calculate union between two five-gram sets.
- Calculate similarity percentage.
- Handle empty sets safely.
- Return structured comparison results.
- Verify the expected pair count using N(N-1)/2.

Formula:

J(A,B) = |A ∩ B| / |A ∪ B| × 100

If both sets are empty, return 0% and flag the comparison for review.

If only one set is empty, return 0%.

### Phase C – OpenMP Implementation
- Identify independent comparison tasks.
- Parallelize pair comparisons using OpenMP.
- Use appropriate scheduling.
- Evaluate static and dynamic scheduling.
- Avoid shared-memory race conditions.
- Test multiple thread counts.
- Ensure results are collected correctly.
- Handle uneven workloads.
- Ensure OpenMP results match sequential results.

### Phase D – Result Preparation and Integration
- Return submission A and B identifiers.
- Return intersection count.
- Return union count.
- Return similarity percentage.
- Preserve relevant review flags.
- Provide matching five-gram information for code highlighting through an agreed interface.
- Support sorting results by similarity.
- Provide complete comparison results to Khadijah for threshold filtering.
- Provide a reusable scoring function to Ismail for MPI integration.

### Phase E – Performance Evaluation
- Measure sequential execution time.
- Measure OpenMP execution time.
- Test one, two and four threads where available.
- Calculate speedup.
- Calculate parallel efficiency.
- Compare execution times.
- Record actual measurements.
- Share performance data with Khadijah.

Speedup:

Sequential Time / Parallel Time

Efficiency:

Speedup / Number of Threads

### Phase F – Testing
- Test identical submissions.
- Test different submissions.
- Test partially similar submissions.
- Test duplicate five-grams.
- Test empty sets.
- Test small datasets.
- Test larger datasets.
- Compare sequential and OpenMP outputs.
- Verify no missing or duplicate pairs.
- Test uneven workloads.

## 3. Files to Create

```text
src/
├── comparison.cpp
└── comparison.h

tests/
├── test_comparison.cpp
├── test_openmp.cpp
└── test_scoring.py

benchmarks/
├── benchmark.cpp
└── results.csv

docs/
└── SARA_TASKS.md
```

Coordinate exact filenames with the existing repository.

## 4. Expected Output

Every comparison should return:

- Submission A ID.
- Submission B ID.
- Intersection count.
- Union count.
- Similarity percentage.
- Review/flag status where applicable.
- Matching five-gram positions or line references where agreed.

## 5. Testing Requirements

- [ ] Jaccard calculation is correct.
- [ ] Identical token sets return 100%.
- [ ] Disjoint non-empty sets return 0%.
- [ ] Partial similarity is calculated correctly.
- [ ] Duplicate five-grams are counted once.
- [ ] Empty-set cases are handled.
- [ ] Sequential execution works.
- [ ] Exactly N(N-1)/2 unique pairs are generated.
- [ ] No duplicate or missing pairs occur.
- [ ] OpenMP execution works.
- [ ] Different thread counts work.
- [ ] Uneven workloads are handled.
- [ ] Sequential and OpenMP scores match.
- [ ] Performance measurements are documented.

## 6. GitHub Working Procedure

1. Clone the repository.
2. Create branch feature/scoring-openmp.
3. Implement sequential scoring first.
4. Add automated tests.
5. Implement OpenMP.
6. Benchmark the implementations.
7. Commit and push changes.
8. Open a pull request.

Suggested commits:

```text
Define comparison data structures
Implement Jaccard similarity scoring
Generate unique comparison pairs
Add sequential comparison tests
Implement OpenMP parallelization
Test multiple thread counts
Add performance measurements
Document scoring implementation
```

## 7. Coordination With Other Members

- Ramsha: Agree on the five-gram representation and receive prepared submission data and line mappings.
- Ismail: Provide a reusable Jaccard scoring function for MPI processes.
- Khadijah: Provide structured comparison results, similarity scores and matching five-gram information for dashboard visualization.

## 8. Completion Criteria

- Correct Jaccard similarity.
- Working sequential comparison.
- Working OpenMP implementation.
- Matching results across execution modes.
- No missing or duplicate pairs.
- No race conditions.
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
- Short explanation for final presentation.
