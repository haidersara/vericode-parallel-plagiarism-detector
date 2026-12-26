
import streamlit as st
import pandas as pd


def rank_results(results):
    comparable = [
        result for result in results
        if result["union_count"] > 0
    ]

    return sorted(
        comparable,
        key=lambda result: result["similarity"],
        reverse=True
    )


def filter_results(results, threshold):
    return [
        result for result in results
        if result["similarity"] >= threshold
    ]


def display_results(results):
    st.subheader("Similarity Results")

    if not results:
        st.info("No similarity results available yet.")
        return

    ranked_results = rank_results(results)

    non_comparable = [
        result for result in results
        if result["union_count"] == 0
    ]

    # Summary metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Compared Pairs", len(results))

    highest = (
        ranked_results[0]["similarity"]
        if ranked_results else None
    )

    col2.metric(
        "Highest Similarity",
        f"{highest:.2f}%" if highest is not None else "N/A"
    )

    average = (
        sum(r["similarity"] for r in ranked_results)
        / len(ranked_results)
        if ranked_results else None
    )

    col3.metric(
        "Average Similarity",
        f"{average:.2f}%" if average is not None else "N/A"
    )

    st.divider()

    # Similarity threshold
    threshold = st.slider(
        "Minimum Similarity Threshold (%)",
        min_value=0,
        max_value=100,
        value=0,
        step=5
    )

    filtered_results = filter_results(
        ranked_results,
        threshold
    )

    # Submission filter
    submissions = sorted({
        name
        for result in ranked_results
        for name in (
            result["submission_a"],
            result["submission_b"]
        )
    })

    selected = st.multiselect(
        "Filter by Submission",
        options=submissions
    )

    if selected:
        filtered_results = [
            result for result in filtered_results
            if result["submission_a"] in selected
            or result["submission_b"] in selected
        ]

    st.caption(
        f"Showing {len(filtered_results)} "
        f"of {len(ranked_results)} comparable pairs."
    )

    # Ranked comparison table
    if filtered_results:
        table = pd.DataFrame([
            {
                "Rank": rank,
                "Submission A": result["submission_a"],
                "Submission B": result["submission_b"],
                "Similarity (%)": round(
                    result["similarity"], 2
                ),
                "Matching Five-Grams": result[
                    "intersection_count"
                ],
                "Union Count": result["union_count"]
            }
            for rank, result in enumerate(
                filtered_results, start=1
            )
        ])

        st.dataframe(
            table,
            width="stretch",
            hide_index=True,
            column_config={
                "Similarity (%)": st.column_config.ProgressColumn(
                    "Similarity (%)",
                    min_value=0,
                    max_value=100,
                    format="%.2f%%"
                )
            }
        )

    else:
        st.warning("No results match the selected filters.")

    # Empty five-gram sets
    if non_comparable:
        st.warning(
            "Some submission pairs contain empty "
            "five-gram sets and are not meaningfully comparable."
        )

        st.dataframe(
            pd.DataFrame([
                {
                    "Submission A": result["submission_a"],
                    "Submission B": result["submission_b"],
                    "Similarity (%)": result["similarity"],
                    "Status": "Not meaningfully comparable"
                }
                for result in non_comparable
            ]),
            width="stretch",
            hide_index=True
        )

    st.caption(
        "High similarity indicates potential similarities "
        "and is not definitive proof of plagiarism."
    )
