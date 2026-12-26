"""CSV reports for completed VeriCode comparison results."""

import csv
import io
from math import isfinite


REPORT_COLUMNS = (
    'Rank', 'Submission A ID', 'Submission A Filename',
    'Submission B ID', 'Submission B Filename', 'Similarity (%)',
    'Intersection Count', 'Union Count', 'Status',
)


def _validate_result(result):
    """Reject malformed results rather than silently creating report values."""
    for key in ('submission_a', 'submission_b'):
        if not isinstance(result.get(key), str) or not result[key].strip():
            raise ValueError(f'Missing or invalid {key}.')
    if result['submission_a'] == result['submission_b']:
        raise ValueError('A comparison must contain two distinct submissions.')
    score = result.get('similarity')
    if type(score) not in (int, float) or not 0 <= score <= 100 or not isfinite(score):
        raise ValueError('Similarity must be a finite percentage from 0 to 100.')
    intersection = result.get('intersection_count')
    union = result.get('union_count')
    if (type(intersection) is not int or type(union) is not int
            or not 0 <= intersection <= union):
        raise ValueError('Invalid intersection or union count.')


def build_report_rows(submissions, results):
    """Rank comparable pairs; retain empty-union pairs separately, unranked."""
    filenames = {s['submission_id']: s['filename'] for s in submissions}
    comparable, non_comparable = [], []
    for result in results:
        _validate_result(result)
        if result['union_count'] > 0:
            comparable.append(result)
        else:
            non_comparable.append(result)
    comparable.sort(key=lambda r: -r['similarity'])

    rows = []
    for i, result in enumerate(comparable + non_comparable, start=1):
        a, b = result['submission_a'], result['submission_b']
        meaningful = result['union_count'] > 0
        rows.append({
            'Rank': i if meaningful else '',
            'Submission A ID': a,
            'Submission A Filename': filenames.get(a, ''),
            'Submission B ID': b,
            'Submission B Filename': filenames.get(b, ''),
            'Similarity (%)': f"{result['similarity']:.2f}",
            'Intersection Count': result['intersection_count'],
            'Union Count': result['union_count'],
            'Status': 'Comparable' if meaningful else 'Not meaningfully comparable',
        })
    return rows


def _spreadsheet_safe(value):
    """Prevent spreadsheet formula interpretation of untrusted identifiers."""
    if isinstance(value, str) and value:
        stripped = value.lstrip()
        if value.startswith(('\t', '\r', '\n')) or stripped.startswith(('=', '+', '-', '@')):
            return "'" + value
    return value


def create_csv(rows):
    """Produce a UTF-8 BOM CSV, with headers and spreadsheet-safe text cells."""
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=REPORT_COLUMNS, lineterminator='\r\n')
    writer.writeheader()
    for row in rows:
        writer.writerow({key: _spreadsheet_safe(value) for key, value in row.items()})
    return stream.getvalue().encode('utf-8-sig')


def display_reports(submissions, results):
    import streamlit as st
    import pandas as pd

    if not results:
        st.info('Run a comparison before exporting reports.')
        return
    try:
        rows = build_report_rows(submissions, results)
    except (ValueError, TypeError, KeyError) as exc:
        st.error(f'Cannot export invalid comparison data: {exc}')
        return

    comparable = sum(row['Union Count'] > 0 for row in rows)
    left, right = st.columns(2)
    left.metric('Reported Pairs', len(rows))
    right.metric('Comparable Pairs', comparable)
    st.subheader('Report Preview')
    st.caption('Exports all available comparison results, independent of filters on the Similarity Results page.')
    if comparable < len(rows):
        st.warning('Empty-union comparisons are unranked and not meaningfully comparable. Their engine-reported scores are retained for transparency.')
    if any(not row['Submission A Filename'] or not row['Submission B Filename'] for row in rows):
        st.warning('Some filenames are unavailable for the reported submission IDs; those filename cells are left blank.')
    st.dataframe(pd.DataFrame(rows, columns=REPORT_COLUMNS), width='stretch', hide_index=True)
    st.download_button(
        label='Download CSV Report',
        data=create_csv(rows),
        file_name='vericode_similarity_report.csv',
        mime='text/csv',
        type='primary',
    )
    st.caption('Similarity is an indicator for review, not proof of plagiarism.')
    st.caption('Text that could be interpreted as a spreadsheet formula is escaped in the CSV.')
