# VeriCode — Performance Visualization and Benchmark Integration

## Status

Phase G implements the performance dashboard and aggregation logic. Actual engine timing collection and cross-mode correctness remain pending integration. `tests/preview_performance.py` uses explicitly synthetic values only; it is never imported by the production application.

## Measurement interface (provisional)

The engine integration should populate `st.session_state.performance_measurements` with a list of dictionaries, one per completed run. Example structure only (not a measured result):

```json
{
  "dataset_id": "dataset100-machineA-build1",
  "timing_scope": "comparison only",
  "submission_count": 100,
  "mode": "openmp",
  "processes": 1,
  "threads_per_process": 4,
  "execution_time_seconds": 4.0
}
```

- `mode`: `sequential`, `openmp`, `mpi`, or `hybrid`.
- `dataset_id`: identify the exact normalized input dataset AND benchmark environment/build; do not reuse across different inputs, hardware or builds. Same submission count alone does not establish equivalence.
- `timing_scope`: use the same definition across modes, e.g. `comparison only` or `end-to-end`. Do not mix them.
- `submission_count`: integer >= 2. Expected comparison pairs are N(N-1)/2, not a measurement of completed work. Confirm completeness through the Phase F validator.
- `processes`, `threads_per_process`: positive actual configured counts. Sequential uses 1×1, OpenMP uses 1×T, MPI uses P×1, hybrid uses P×T. The interface assumes uniform thread counts per rank. Workers are logical configured workers, not measured physical cores.
- `execution_time_seconds`: positive finite wall-clock duration, measured by the engine, not an estimate. Only record completed successful runs, not failed or partial work.
- The dashboard clears these measurements when uploaded submissions change or are cleared. If integration requires persistent benchmark history, store it separately with provenance.

## Benchmark procedure

1. Agree on the result and timing schemas with Ramsha, Sara and Ismail. Freeze the normalized input and executable/build settings for each experiment.
2. Select small and larger datasets and record their unique IDs, hardware, OS, compiler settings, process/thread counts and timing scope.
3. Run all available modes on identical input. Use Phase F to validate complete pair coverage, scores and counts; resolve inconsistencies before making performance claims.
4. Measure wall-clock duration consistently. For OpenMP, use an elapsed wall-clock timer; for MPI/hybrid, use synchronized boundaries and a maximum elapsed duration across ranks when timing a distributed comparison. Include/exclude process startup, preprocessing, communication and output consistently according to scope.
5. Use a documented warm-up policy and at least three measured repetitions per configuration. Record each successful run. Avoid unrelated workloads and note oversubscription or resource limits.
6. Populate the dashboard interface with the actual measured runs; record provenance and verify the values independently.
7. Repeat for different dataset sizes and thread/process configurations. Do not report synthetic preview numbers as project results.

## Calculations

For each dataset and timing scope, calculate the median of measured wall-clock seconds per execution configuration. Let T1 be the median sequential time and Tp the median configuration time.

- Speedup = T1 / Tp
- Configured workers = MPI processes × threads per process
- Parallel efficiency (%) = speedup / configured workers × 100

If no corresponding sequential baseline exists, speedup and efficiency remain unavailable; execution times can still be displayed. Efficiency can exceed 100% in a superlinear case; investigate rather than clipping. Do not infer scalability from one dataset or a single run.

## Test and acceptance checklist

```bash
python -m pytest tests/ -v
PYTHONPATH="$PWD" python -m streamlit run tests/preview_performance.py --server.port 8503
```

- [ ] Local automated suite passes.
- [ ] Synthetic preview displays time, speedup, efficiency, process/thread counts and run counts correctly.
- [ ] Production Performance Analysis page shows N/A when no measurements exist.
- [ ] Actual engine timings collected under comparable conditions.
- [ ] Cross-mode correctness verified on actual outputs.
- [ ] Actual results shown and independently checked against raw measured timings.
- [ ] Dashboard usability and integration reviewed by team.

The first three items validate the dashboard implementation; the remaining items validate the integrated project.
