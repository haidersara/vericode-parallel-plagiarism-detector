# VeriCode — Phase F: System Validation

## Status and scope

This module checks result data; it does not run the sequential, OpenMP, MPI or hybrid engines or change the Streamlit dashboard. Synthetic fixture results are not measurements or evidence of real engine correctness. The actual integration remains pending until all engines and their shared schema are available.

## Run the validator

From the repository root with the virtual environment active:

```bash
python -m pytest tests/ -v
python -m app.components.system_validation tests/fixtures/validation/synthetic_outputs.json
```

The fixture contains three synthetic submissions, three expected pairs and four synthetic mode outputs, with six cross-mode comparisons. Exit codes: 0 = pass, 1 = failed checks, 2 = pending or invalid input. The JSON report separates each mode's errors, observed pair count, empty-union count and cross-mode status. A missing mode is pending, not a pass.

## Integration contract (provisional)

Create one JSON bundle per dataset/run configuration, using the same normalized input and exact same submission identifiers for every engine. Adapt real outputs to this schema only after confirming the common result interface with the team. The key `similarity` holds a percentage, not a fraction. An example with only one available mode:

```json
{
  "submission_ids": ["S001", "S002"],
  "modes": {
    "sequential": [
      {"submission_a": "S001", "submission_b": "S002", "similarity": 60.0,
       "intersection_count": 3, "union_count": 5}
    ]
  }
}
```

Other accepted mode keys are `openmp`, `mpi`, and `hybrid`. Each value is a list of records with the same fields. Pair order and row order are irrelevant. Omit an unavailable mode; an empty array for an expected nonempty comparison set is a failure. Do not fabricate missing outputs.

Optional `reference_five_grams` maps every submission ID to a list of five-token arrays, each token a string. The validator builds unique sets and independently checks intersection and union counts against those sets. Use hand-verified or independently generated reference grams; reusing erroneous preprocessing output cannot establish preprocessing correctness. Without reference grams, the validator checks score arithmetic and cross-mode agreement, not the underlying count accuracy. Keep raw engine outputs and conversion details for audit.

## Validation rules

- All unique unordered pairs must appear exactly once in each supplied mode: N(N-1)/2.
- IDs must belong to the expected dataset and be distinct within a pair.
- Counts are nonnegative integers with intersection no greater than union.
- Scores are finite percentages in [0, 100], agreeing with 100 × intersection/union within 0.005001 percentage points (allows two-decimal rounding). Prefer full precision from engines.
- Two empty sets have 100% by the project convention but are flagged as non-comparable; one empty set and a nonempty set give 0%.
- All available mode pairs must agree on counts and scores; missing modes remain pending.
- `PASS` means the supplied outputs satisfy these checks, not that preprocessing, UI, execution or performance are independently proven correct.

## Real integration test plan

| Test | Expected outcome | Real run status |
|---|---|---|
| Three C++ fixtures | 3 unique pairs per mode | Pending |
| Identical and renamed identifiers | Compare against independently verified normalized five-grams | Pending |
| Different or disjoint inputs | Expected counts and scores | Pending |
| Short inputs / empty gram sets | Documented empty-set convention and non-comparable warning | Pending |
| 100 submissions | 4,950 unique pairs per mode | Pending |
| All four modes | Six cross-mode checks pass | Pending |
| Dashboard, small and larger inputs | Correct results, filtering, code comparison and export | Pending |
| CSV actual download | File opens and matches real engine results | Pending |
| Original line mapping | Highlights match independently inspected source lines | Pending |

For each real run, record date, commit IDs, dataset manifest (file hashes recommended), preprocessing settings, threads/processes, command, exit status, raw outputs, validation report and any discrepancies. Validate on the same inputs across modes; this module cannot independently prove that inputs or configurations were identical. Do not record performance values until measured (Phase G).

## Usability and issue log

Record each issue with: date, dataset, steps to reproduce, expected behavior, observed behavior, severity, owner, and resolution. Known integration dependencies: engine execution disabled, result ingestion not connected, matching-line data unavailable until provided by preprocessing, and actual performance measurements unavailable. Recheck these items once integrated. Upload interface may display Streamlit's transport limit even when application validation enforces a smaller limit; align those limits during integration.

## Coordination

- Ramsha: normalized input, original line mapping and independently checked five-gram examples.
- Sara: shared result schema, sequential and OpenMP output.
- Ismail: MPI and hybrid output using the same schema.
- Khadijah: validation, dashboard checks and issue log.
