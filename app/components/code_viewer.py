"""Read-only side-by-side source viewer for VeriCode."""

from html import escape
from math import isfinite


def normalize_matched_lines(values, line_count):
    """Accept only valid, one-based source line numbers.

    None means mappings are absent or invalid; an empty set means the
    engine explicitly reported no matching lines for this source.
    """
    if not isinstance(values, (list, tuple, set)):
        return None
    if any(type(n) is not int or not 1 <= n <= line_count for n in values):
        return None
    return set(values)


def render_source_html(source, matched_lines=None):
    """Escape all source text before placing it in read-only HTML."""
    lines = source.splitlines()
    matched = matched_lines or set()
    rows = []
    for number, line in enumerate(lines, start=1):
        highlight = number in matched
        row_style = (
            'background:rgba(234,179,8,.22);border-left:3px solid #ca8a04;'
            if highlight else 'border-left:3px solid transparent;'
        )
        marker = '▸' if highlight else ''
        rows.append(
            f'<div style="display:flex;min-width:max-content;{row_style}">'
            '<span style="display:inline-block;width:4.3em;flex:none;'
            'text-align:right;padding-right:12px;opacity:.8;user-select:none;">'
            f'{marker} {number}</span>'
            f'<span style="white-space:pre;">{escape(line, quote=True) or " "}</span>'
            '</div>'
        )
    return (
        '<div style="overflow:auto;height:420px;border:1px solid rgba(128,128,128,.4);'
        'border-radius:8px;padding:8px 0;font-family:monospace;font-size:13px;'
        'line-height:1.55;tab-size:4;">' + ''.join(rows) + '</div>'
    )


def get_available_results(submissions, results):
    """Return result records that can be linked to two loaded source files."""
    ids = {submission['submission_id'] for submission in submissions}
    return [
        result for result in results
        if result['submission_a'] in ids
        and result['submission_b'] in ids
        and result['submission_a'] != result['submission_b']
    ]


def _render_submission(st, submission, matches):
    st.markdown('**Source file**')
    st.text(submission['filename'])
    st.caption('Submission ID')
    st.text(submission['submission_id'])
    source = submission['source']
    if matches is None:
        st.caption('Matching-line information unavailable.')
    else:
        st.caption(f'{len(matches)} highlighted source line(s).')
    st.markdown(render_source_html(source, matches), unsafe_allow_html=True)


def display_code_comparison(submissions, results):
    import streamlit as st

    if len(submissions) < 2:
        st.info('Upload at least two valid C++ submissions in Submission Analysis.')
        return

    by_id = {submission['submission_id']: submission for submission in submissions}
    available_results = get_available_results(submissions, results)
    result = None

    if available_results:
        if len(available_results) < len(results):
            st.warning('Some comparison results could not be linked to loaded submission IDs.')
        index = st.selectbox(
            'Select a comparison pair',
            options=list(range(len(available_results))),
            format_func=lambda i: (
                f"{available_results[i]['submission_a']} vs "
                f"{available_results[i]['submission_b']}"
            ),
        )
        result = available_results[index]
        left_id, right_id = result['submission_a'], result['submission_b']
    else:
        if results:
            st.warning('No result pairs could be linked to loaded submission IDs.')
        st.info('Manual source preview only. Similarity scores and matching lines require engine integration.')
        ids = list(by_id)
        left_control, right_control = st.columns(2)
        with left_control:
            left_id = st.selectbox('First submission', ids, key='viewer_left')
        with right_control:
            right_id = st.selectbox(
                'Second submission',
                [sid for sid in ids if sid != left_id],
                key='viewer_right',
            )

    left, right = by_id[left_id], by_id[right_id]
    left_matches = right_matches = None

    if result is not None:
        score = result.get('similarity')
        comparable = result.get('union_count', 0) > 0
        if comparable and type(score) in (int, float) and isfinite(score) and 0 <= score <= 100:
            st.metric('Similarity', f'{score:.2f}%')
        else:
            st.metric('Similarity', 'N/A')
            st.caption('This comparison is not meaningfully comparable or its score is unavailable.')

        # Provisional dashboard adapter contract: one-based original source
        # line numbers, provided by the integrated preprocessing/matching pipeline.
        # Do not infer matching lines from raw source text or similarity alone.
        if comparable:
            left_matches = normalize_matched_lines(
                result.get('matched_lines_a'), len(left['source'].splitlines())
            )
            right_matches = normalize_matched_lines(
                result.get('matched_lines_b'), len(right['source'].splitlines())
            )

        if left_matches is None or right_matches is None:
            st.info('Matching-line mappings are unavailable or invalid for one or both files.')
        elif not left_matches and not right_matches:
            st.info('No matching source lines were reported for this pair.')
        else:
            st.caption('Yellow background and ▸ indicate matching original source lines reported by the engine.')

    left_col, right_col = st.columns(2)
    with left_col:
        _render_submission(st, left, left_matches)
    with right_col:
        _render_submission(st, right, right_matches)

    st.caption('Matching sections and similarity scores are indicators for review, not proof of plagiarism.')
