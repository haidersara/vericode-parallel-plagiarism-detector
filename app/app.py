
import streamlit as st
import pandas as pd

from components.results import display_results
from components.input_handler import (
    validate_files,
    calculate_pairs
)


# Page configuration
st.set_page_config(
    page_title="VeriCode",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Initialize session state
if "submissions" not in st.session_state:
    st.session_state.submissions = []

if "results" not in st.session_state:
    st.session_state.results = []


# Sidebar
with st.sidebar:
    st.title("🛡️ VeriCode")
    st.caption("Parallel Plagiarism Detection System")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Submission Analysis",
            "Similarity Results",
            "Code Comparison",
            "Performance Analysis",
            "Reports"
        ]
    )

    st.divider()
    st.subheader("Execution Modes")

    st.caption("Sequential — Pending integration")
    st.caption("OpenMP — Pending integration")
    st.caption("MPI — Pending integration")
    st.caption("Hybrid — Pending integration")

    st.divider()
    st.caption("VeriCode | PDC Project")


# ==================================================
# OVERVIEW PAGE
# ==================================================

if page == "Overview":

    st.title("VeriCode")
    st.subheader("Parallel Plagiarism Detection System")

    st.write(
        "Analyze similarities between C++ programming "
        "submissions using token-based analysis and "
        "parallel computing."
    )

    st.info(
        "Development preview: comparison engines "
        "are pending integration."
    )

    col1, col2, col3, col4 = st.columns(4)

    total = len(st.session_state.submissions)

    comparable_results = [
        result
        for result in st.session_state.results
        if result["union_count"] > 0
    ]

    highest_similarity = max(
        (result["similarity"] for result in comparable_results),
        default=None
    )

    col1.metric("Submissions", total)

    col2.metric(
        "Possible Comparisons",
        calculate_pairs(total)
    )

    col3.metric(
        "Highest Similarity",
        f"{highest_similarity:.2f}%"
        if highest_similarity is not None
        else "N/A"
    )

    col4.metric("Execution Time", "N/A")

    st.divider()

    st.subheader("System Workflow")

    st.markdown("""
    1. Upload C++ source files.
    2. Tokenize and normalize source code.
    3. Generate token five-grams.
    4. Calculate Jaccard similarity.
    5. Execute sequential or parallel comparisons.
    6. Visualize and export results.
    """)

    st.divider()

    st.subheader("Supported Technologies")

    st.write(
        "Python · C++17 · Pygments · OpenMP · "
        "MPI · Streamlit · Plotly"
    )

    st.caption(
        "Similarity scores indicate potential similarities "
        "and are not definitive proof of plagiarism."
    )


# ==================================================
# SUBMISSION ANALYSIS PAGE
# ==================================================

elif page == "Submission Analysis":

    st.title("Submission Analysis")

    st.write(
        "Upload C++ programming submissions "
        "to prepare them for similarity analysis."
    )

    uploaded_files = st.file_uploader(
        "Upload C++ submissions",
        type=["cpp"],
        accept_multiple_files=True,
        help="Upload at least two .cpp files. "
             "Maximum 5 MB per file."
    )

    if uploaded_files:

        valid_files, errors = validate_files(uploaded_files)

        # Remove outdated results when submissions change
        if valid_files != st.session_state.submissions:
            st.session_state.results = []

        st.session_state.submissions = valid_files

        for error in errors:
            st.error(error)

        if valid_files:
            st.success(
                f"{len(valid_files)} valid submission(s)."
            )

    else:

        valid_files = st.session_state.submissions

        if valid_files:

            if st.button("Clear saved submissions"):
                st.session_state.submissions = []
                st.session_state.results = []
                st.rerun()

    if valid_files:

        total_files = len(valid_files)
        total_pairs = calculate_pairs(total_files)

        col1, col2, col3 = st.columns(3)

        col1.metric("Valid Submissions", total_files)
        col2.metric("Comparison Pairs", total_pairs)

        col3.metric(
            "Total Size",
            f"{sum(f['size'] for f in valid_files) / 1024:.2f} KB"
        )

        st.subheader("Uploaded Submissions")

        table = pd.DataFrame([
            {
                "Submission": file["filename"],
                "Size (KB)": round(file["size"] / 1024, 2),
                "Status": "Valid"
            }
            for file in valid_files
        ])

        st.dataframe(
            table,
            width="stretch",
            hide_index=True
        )

        st.subheader("Source Code Preview")

        selected_file = st.selectbox(
            "Select a submission",
            options=[
                file["filename"]
                for file in valid_files
            ]
        )

        for file in valid_files:

            if file["filename"] == selected_file:

                st.code(
                    file["source"],
                    language="cpp",
                    line_numbers=True
                )

                break

        if total_files < 2:

            st.warning(
                "At least two valid submissions are required."
            )

    st.divider()

    st.subheader("Execution Configuration")

    st.selectbox(
        "Execution Mode",
        [
            "Sequential",
            "OpenMP",
            "MPI",
            "Hybrid MPI + OpenMP"
        ],
        disabled=True
    )

    st.button(
        "Run Analysis",
        type="primary",
        disabled=True
    )

    st.info(
        "Execution engines are pending integration."
    )

# ==================================================
# SIMILARITY RESULTS PAGE
# ==================================================

elif page == "Similarity Results":

    st.title("Similarity Analysis")

    st.write(
        "View ranked similarity scores, matching five-gram "
        "counts and filter submission comparisons."
    )

    display_results(st.session_state.results)
# ==================================================
# CODE COMPARISON PAGE
# ==================================================

elif page == "Code Comparison":

    st.title("Code Comparison")

    st.write(
        "Inspect matching source code sections "
        "side by side."
    )

    st.info(
        "No comparison results available yet."
    )
# ==================================================
# PERFORMANCE ANALYSIS PAGE
# ==================================================

elif page == "Performance Analysis":

    st.title("Performance Analysis")

    st.write(
        "Evaluate the performance of sequential and "
        "parallel execution modes."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Execution Time", "N/A")
    col2.metric("Speedup", "N/A")
    col3.metric("Parallel Efficiency", "N/A")

    st.info(
        "Actual execution measurements are not available yet."
    )


# ==================================================
# REPORTS PAGE
# ==================================================

elif page == "Reports":

    st.title("Reports")

    st.write(
        "Export similarity analysis results in CSV format."
    )

    st.info(
        "Run a comparison before exporting reports."
    )
