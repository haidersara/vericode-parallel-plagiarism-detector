"""Performance calculation and display for measured engine runs (Python 3.9+)."""
from collections import defaultdict
from math import isfinite
from statistics import median

MODES = ("sequential", "openmp", "mpi", "hybrid")
LABELS = dict(zip(MODES, ("Sequential", "OpenMP", "MPI", "Hybrid")))


def summarize_performance(records):
    """Group repeated timings by dataset, timing scope and configuration.

    Each input record represents one run. IDs must identify identical inputs
    and the same benchmark environment. Seconds are positive wall-clock times.
    No baseline is invented for a group without a sequential run.
    """
    groups = defaultdict(list)
    dataset_sizes = {}
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("Each measurement must be a dictionary.")
        try:
            dataset = record["dataset_id"]
            scope = record["timing_scope"]
            mode = record["mode"]
            n = record["submission_count"]
            processes = record["processes"]
            threads = record["threads_per_process"]
            seconds = record["execution_time_seconds"]
        except KeyError as exc:
            raise ValueError(f"Missing measurement field: {exc.args[0]}") from exc
        if not all(isinstance(s, str) and s.strip() for s in (dataset, scope)):
            raise ValueError("Dataset ID and timing scope must be nonempty strings.")
        if mode not in MODES:
            raise ValueError("Unknown execution mode.")
        if any(type(v) is not int or v < 1 for v in (n, processes, threads)) or n < 2:
            raise ValueError("Invalid submission or worker count.")
        if (mode == "sequential" and (processes, threads) != (1, 1)
                or mode == "openmp" and processes != 1
                or mode == "mpi" and threads != 1):
            raise ValueError("Worker configuration does not match execution mode.")
        if type(seconds) not in (int, float) or not isfinite(seconds) or seconds <= 0:
            raise ValueError("Execution time must be finite and positive.")
        if dataset in dataset_sizes and dataset_sizes[dataset] != n:
            raise ValueError("Dataset ID reused with different submission counts.")
        dataset_sizes[dataset] = n
        groups[(dataset, scope, mode, processes, threads)].append(seconds)

    rows = []
    for (dataset, scope, mode, processes, threads), times in sorted(
        groups.items(), key=lambda item: (item[0][0], item[0][1], MODES.index(item[0][2]), item[0][3], item[0][4])
    ):
        elapsed = median(times)
        baseline = groups.get((dataset, scope, "sequential", 1, 1))
        speedup = median(baseline) / elapsed if baseline else None
        workers = processes * threads
        efficiency = speedup / workers * 100 if speedup is not None else None
        if speedup is not None and (not isfinite(speedup) or not isfinite(efficiency)):
            raise ValueError("Derived performance metrics exceed numeric range.")
        n = dataset_sizes[dataset]
        rows.append(dict(dataset_id=dataset, timing_scope=scope, mode=mode,
                         submission_count=n, comparison_pairs=n*(n-1)//2,
                         processes=processes, threads_per_process=threads, workers=workers,
                         runs=len(times), execution_time_seconds=elapsed,
                         speedup=speedup, efficiency_percent=efficiency))
    return rows


def display_performance(records):
    """Render only supplied measurements. Synthetic inputs belong in test preview."""
    import pandas as pd
    import streamlit as st

    if not records:
        st.info("Actual execution measurements are not available yet. Engine integration is pending.")
        a, b, c = st.columns(3)
        a.metric("Execution Time", "N/A")
        b.metric("Speedup", "N/A")
        c.metric("Parallel Efficiency", "N/A")
        return
    try:
        rows = summarize_performance(records)
    except (ValueError, TypeError, OverflowError) as exc:
        st.error(f"Invalid performance measurements: {exc}")
        return
    datasets = sorted({r["dataset_id"] for r in rows})
    dataset = st.selectbox("Benchmark dataset", datasets)
    scopes = sorted({r["timing_scope"] for r in rows if r["dataset_id"] == dataset})
    scope = st.selectbox("Timing scope", scopes)
    selected = [r for r in rows if r["dataset_id"] == dataset and r["timing_scope"] == scope]
    fastest = min(selected, key=lambda r: r["execution_time_seconds"])
    baseline = next((r for r in selected if r["mode"] == "sequential"), None)
    a, b, c = st.columns(3)
    a.metric("Fastest Median Time", f"{fastest['execution_time_seconds']:.4g} s")
    b.metric("Fastest Configuration Speedup", f"{fastest['speedup']:.2f}×" if baseline else "N/A")
    c.metric("Fastest Configuration Efficiency", f"{fastest['efficiency_percent']:.2f}%" if baseline else "N/A")
    st.caption(f"{selected[0]['submission_count']} submissions · {selected[0]['comparison_pairs']} expected comparison pairs · {scope}")
    if baseline is None:
        st.warning("No sequential baseline for this dataset and scope. Speedup and efficiency are unavailable.")
    frame = pd.DataFrame([{
        "Configuration": f"{LABELS[r['mode']]} ({r['processes']}P × {r['threads_per_process']}T)",
        "Processes": r["processes"], "Threads per process": r["threads_per_process"],
        "Workers": r["workers"], "Runs": r["runs"],
        "Median time (s)": r["execution_time_seconds"], "Speedup (×)": r["speedup"],
        "Efficiency (%)": r["efficiency_percent"]
    } for r in selected])
    st.subheader("Execution Time Comparison")
    st.bar_chart(frame.set_index("Configuration")[["Median time (s)"]])
    if baseline:
        st.subheader("Speedup")
        st.bar_chart(frame.set_index("Configuration")[["Speedup (×)"]])
        st.subheader("Parallel Efficiency")
        st.bar_chart(frame.set_index("Configuration")[["Efficiency (%)"]])
    st.subheader("Performance Measurements")
    st.dataframe(frame, hide_index=True, width="stretch")
    st.caption("Median wall-clock time across supplied runs. Speedup = sequential median / configuration median; efficiency = speedup / (processes × threads per process) × 100. Efficiency may exceed 100% (superlinear speedup). Comparisons require the same inputs, hardware and timing scope.")
