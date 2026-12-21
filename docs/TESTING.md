# VeriCode – Testing and Validation Plan

## 1. Purpose

This document defines how VeriCode components will be tested and validated.

## 2. Preprocessing Tests

| Test | Expected Result |
|---|---|
| Valid C++ file | Successfully read |
| Multiple C++ files | All files processed |
| Comments | Removed from token stream |
| Different whitespace | Same normalized tokens |
| Different variable names | Consistent identifier normalization |
| Empty file | Safely handled |
| Invalid file | Clear error message |

## 3. Algorithm Tests

| Test Case | Expected Similarity |
|---|---:|
| Identical non-empty token sets | 100% |
| Completely disjoint non-empty sets | 0% |
| Three common items and five union items | 60% |
| One empty set | 0% |
| Both empty sets | Defined documented convention |

## 4. Sequential Engine Tests

- Verify all unique pairs are generated.
- Verify scores against manually calculated examples.
- Verify result structure.
- Verify no duplicate comparisons.

## 5. OpenMP Tests

- Run using one thread.
- Run using two threads.
- Run using four threads where available.
- Compare results with sequential execution.
- Check for race conditions.
- Test small and larger datasets.

## 6. MPI Tests

- Run using one process.
- Run using multiple processes.
- Test uneven comparison workloads.
- Verify all pairs are processed.
- Verify result collection.
- Compare results with sequential execution.

## 7. Hybrid Tests

- Test combinations of MPI processes and OpenMP threads.
- Verify correct work distribution.
- Check for duplicated or missing comparisons.
- Compare hybrid scores with sequential scores.

## 8. Dashboard Tests

- Verify application startup.
- Test file input.
- Test execution mode selection.
- Verify result display.
- Verify result sorting and filtering.
- Verify code comparison.
- Test CSV export.
- Verify performance charts.

## 9. Performance Testing

Record:

- Dataset size.
- Number of comparison pairs.
- Process count.
- Thread count.
- Execution time.
- Speedup.
- Parallel efficiency.

Speedup = Sequential Time / Parallel Time

Efficiency = Speedup / Number of processing units

Use repeated runs and report average execution time. Exclude preprocessing time from comparison-engine measurements unless it is explicitly reported separately.

## 10. Integration Testing

- Verify preprocessing output is accepted by the comparison engine.
- Verify MPI and OpenMP use the same input format.
- Verify dashboard receives valid results.
- Verify CSV export contains the correct values.
- Verify all modes return equivalent similarity scores.

## 11. Test Status

| Component | Status |
|---|---|
| Preprocessing | Not started |
| Sequential engine | Not started |
| OpenMP | Not started |
| MPI | Not started |
| Hybrid | Not started |
| Dashboard | Not started |
| Full integration | Not started |

Update this table only when testing has actually been completed.
