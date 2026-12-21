# VERICODE – INDIVIDUAL WORK PLAN

## Member 1: Ismail

**Assigned Module:** MPI and Parallel System Integration

**Project:** Parallel Plagiarism Detection System

**Primary Responsibility:** Develop distributed comparison using MPI and integrate the parallel execution engine.

---

## 1. Module Objective

Implement MPI-based distributed processing so that multiple processes can perform code similarity comparisons simultaneously.

The MPI implementation must distribute comparison pairs among available processes, collect results and ensure that each pair is processed exactly once.

## 2. Assigned Tasks

### Phase A – Understanding and Setup

- Understand the complete VeriCode architecture.
- Learn MPI initialization and process management.
- Understand MPI ranks and communicators.
- Set up and test the MPI development environment.
- Coordinate interfaces with the preprocessing and scoring members.

### Phase B – MPI Implementation

- Initialize MPI using MPI_Init.
- Identify the number of processes using MPI_Comm_size.
- Identify process rank using MPI_Comm_rank.
- Distribute comparison tasks among processes.
- Ensure comparison pairs are uniquely assigned.
- Handle workloads that cannot be divided equally.
- Collect results from all processes.
- Use appropriate MPI communication operations such as MPI_Gather or MPI_Gatherv.

### Phase C – Integration

- Connect the MPI engine with the shared similarity calculation module.
- Receive prepared token data from the preprocessing pipeline.
- Ensure MPI uses the same scoring algorithm as sequential execution.
- Return results in the agreed output format.

### Phase D – Testing

- Test using different numbers of MPI processes.
- Test uneven workloads.
- Test small and larger datasets.
- Check for missing or duplicated comparison pairs.
- Compare MPI results with sequential results.

## 3. Files to Create

```text
src/
├── engine.cpp
└── mpi_engine.h

docs/
└── ISMAIL_TASKS.md

tests/
└── test_mpi.py
```

Coordinate the final filenames with the team before integration.

## 4. Expected Output

The MPI engine should return:

- First submission identifier.
- Second submission identifier.
- Number of shared five-grams.
- Number of unique five-grams in the union.
- Similarity percentage.

Every comparison pair must appear exactly once.

## 5. Testing Requirements

- [ ] MPI initializes successfully.
- [ ] Multiple processes execute successfully.
- [ ] Comparison tasks are distributed correctly.
- [ ] Uneven workloads are handled.
- [ ] Results are collected correctly.
- [ ] No duplicate pairs are generated.
- [ ] MPI scores match sequential scores.

## 6. GitHub Working Procedure

1. Clone the project repository.
2. Create a branch named `feature/mpi-engine`.
3. Work only on the assigned module.
4. Commit changes regularly.
5. Push the branch.
6. Create a pull request.
7. Explain the implementation and testing results.

Example commits:

```text
Setup MPI execution environment
Implement MPI process management
Distribute comparison pairs
Collect distributed comparison results
Test MPI execution
```

## 7. Coordination With Other Members

- Ramsha: Receive prepared token data and agree on its format.
- Sara: Use the shared Jaccard scoring implementation.
- Khadijah: Provide results in the format required by the dashboard.

Do not independently create a different similarity algorithm.

## 8. Completion Criteria

The module is considered complete when:

- MPI execution works.
- All comparison pairs are processed.
- Distributed results are correctly collected.
- Similarity scores match sequential execution.
- Code is committed and documented.
- The module can be integrated into VeriCode.

## 9. Daily Progress Report

Update this section regularly:

| Day | Work Completed | Status |
|---|---|---|
| Day 1 | MPI setup | Pending |
| Day 2 | Process management | Pending |
| Day 3 | Task distribution | Pending |
| Day 4 | Result collection | Pending |
| Day 5 | Integration and testing | Pending |

## 10. Final Deliverables

- MPI source code.
- MPI testing results.
- Integration documentation.
- GitHub commits and pull request.
- Short explanation of the MPI implementation for the final presentation.
