
# VERICODE – INDIVIDUAL WORK PLAN

## Member 1: Ismail

**Assigned Module:** MPI and Parallel System Integration

**Primary Responsibility:** Develop distributed comparison using MPI and integrate MPI, OpenMP and hybrid execution.

## 1. Module Objective

Implement MPI-based distributed processing so multiple processes can perform code similarity comparisons simultaneously.

Every comparison pair must be processed exactly once, and distributed results must match sequential results.

## 2. Assigned Tasks

### Phase A – Understanding and Setup
- Understand the complete VeriCode architecture.
- Set up and test the MPI development environment.
- Understand MPI ranks, communicators and processes.
- Coordinate input and output formats with Ramsha, Sara and Khadijah.

### Phase B – MPI Implementation
- Initialize MPI using MPI_Init.
- Identify process count using MPI_Comm_size.
- Identify process rank using MPI_Comm_rank.
- Distribute unique comparison pairs among processes.
- Handle uneven workloads.
- Reuse Sara's shared Jaccard scoring function.
- Collect results using MPI_Gather or MPI_Gatherv.
- Ensure no missing or duplicate comparison pairs.

### Phase C – Hybrid MPI + OpenMP Integration
- Integrate MPI process-level distribution with OpenMP threads.
- Distribute comparison tasks among MPI processes.
- Parallelize local comparison tasks using Sara's OpenMP implementation.
- Avoid CPU oversubscription.
- Collect results from all processes.
- Ensure hybrid results match sequential results.

### Phase D – Integration
- Receive prepared five-grams from Ramsha.
- Reuse Sara's similarity calculation.
- Return structured results to Khadijah.
- Maintain consistent result fields across execution modes.

### Phase E – Testing
- Test different MPI process counts.
- Test uneven workloads.
- Test small and large datasets.
- Verify no missing or duplicate pairs.
- Compare MPI and hybrid results against sequential results.

## 3. Files to Create

```text
src/
├── engine.cpp
└── mpi_engine.h

tests/
└── test_mpi.py

docs/
└── ISMAIL_TASKS.md
```

## 4. Expected Output

- First submission ID.
- Second submission ID.
- Intersection count.
- Union count.
- Similarity percentage.
- Review/flag information where applicable.

Every comparison pair must appear exactly once.

## 5. Testing Requirements

- [ ] MPI initializes successfully.
- [ ] Multiple processes execute successfully.
- [ ] Comparison pairs are distributed correctly.
- [ ] Uneven workloads are handled.
- [ ] Results are collected correctly.
- [ ] No duplicate or missing pairs occur.
- [ ] MPI scores match sequential scores.
- [ ] Hybrid MPI + OpenMP works.
- [ ] Hybrid results match sequential results.

## 6. GitHub Working Procedure

1. Clone the repository.
2. Create branch feature/mpi-engine.
3. Implement the assigned module.
4. Add automated tests.
5. Commit and push changes.
6. Open a pull request.
7. Explain implementation and testing results.

Suggested commits:

```text
Setup MPI execution environment
Implement MPI process management
Distribute comparison pairs
Collect distributed comparison results
Integrate hybrid MPI OpenMP execution
Test MPI and hybrid execution
```

## 7. Coordination With Other Members

- Ramsha: Receive prepared token data and submission information.
- Sara: Reuse the shared Jaccard scoring implementation.
- Khadijah: Provide results in the dashboard's agreed format.

Do not independently implement another similarity algorithm.

## 8. Completion Criteria

- MPI execution works.
- Every comparison pair is processed exactly once.
- Uneven workloads are handled.
- Distributed results are correctly collected.
- MPI and hybrid results match sequential results.
- Tests and documentation are complete.
- Code is committed and integrated.

## 9. Daily Progress Report

| Day | Work Completed | Status |
|---|---|---|
| Day 1 | MPI setup and architecture review | Pending |
| Day 2 | Process management | Pending |
| Day 3 | Pair distribution | Pending |
| Day 4 | Result collection and hybrid integration | Pending |
| Day 5 | Testing and integration | Pending |

## 10. Final Deliverables

- MPI source code.
- Hybrid MPI + OpenMP integration.
- MPI testing results.
- Integration documentation.
- GitHub commits and pull request.
- Short explanation for final presentation.
