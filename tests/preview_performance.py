"""Standalone manual test; never imported by production dashboard."""
import streamlit as st
from app.components.performance import display_performance

st.set_page_config(page_title="VeriCode Performance Test", layout="wide")
st.title("VeriCode — Performance Visualization Test")
st.warning("Synthetic timing data only. No actual execution engines were benchmarked.")
records = []
for mode, processes, threads, timings in [
    ("sequential", 1, 1, [11.8, 12.0, 12.2]),
    ("openmp", 1, 4, [3.9, 4.0, 4.1]),
    ("mpi", 4, 1, [4.7, 4.8, 4.9]),
    ("hybrid", 2, 4, [2.3, 2.4, 2.5]),
]:
    for seconds in timings:
        records.append(dict(dataset_id="synthetic-100", timing_scope="comparison only",
                            submission_count=100, mode=mode, processes=processes,
                            threads_per_process=threads, execution_time_seconds=seconds))
display_performance(records)
