import csv
import io

import pytest

from app.components.report_export import (
    REPORT_COLUMNS,
    build_report_rows,
    create_csv,
)


@pytest.fixture
def submissions():
    return [
        {'submission_id': 'S001', 'filename': 'student1.cpp'},
        {'submission_id': 'S002', 'filename': 'student2.cpp'},
        {'submission_id': 'S003', 'filename': 'student3.cpp'},
    ]


@pytest.fixture
def results():
    return [
        {'submission_a': 'S002', 'submission_b': 'S003', 'similarity': 30.0,
         'intersection_count': 15, 'union_count': 50},
        {'submission_a': 'S001', 'submission_b': 'S002', 'similarity': 90.0,
         'intersection_count': 45, 'union_count': 50},
        {'submission_a': 'S001', 'submission_b': 'S003', 'similarity': 60.0,
         'intersection_count': 30, 'union_count': 50},
    ]


def read_csv(data):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'), newline='')))


def test_ranked_export(submissions, results):
    rows = build_report_rows(submissions, results)
    assert [r['Rank'] for r in rows] == [1, 2, 3]
    assert [r['Similarity (%)'] for r in rows] == ['90.00', '60.00', '30.00']
    assert results[0]['similarity'] == 30.0


def test_identifiers_and_filenames(submissions, results):
    row = build_report_rows(submissions, results)[0]
    assert row['Submission A ID'] == 'S001'
    assert row['Submission A Filename'] == 'student1.cpp'
    assert row['Submission B ID'] == 'S002'
    assert row['Submission B Filename'] == 'student2.cpp'


def test_counts_and_csv_roundtrip(submissions, results):
    data = create_csv(build_report_rows(submissions, results))
    rows = read_csv(data)
    assert len(rows) == 3
    assert rows[0]['Intersection Count'] == '45'
    assert rows[0]['Union Count'] == '50'
    assert tuple(rows[0]) == REPORT_COLUMNS
    assert data.startswith(b'\xef\xbb\xbf')


def test_empty_results():
    assert build_report_rows([], []) == []
    assert read_csv(create_csv([])) == []
    assert create_csv([]).decode('utf-8-sig').strip().split(',') == list(REPORT_COLUMNS)


def test_non_comparable_is_retained_but_unranked(submissions, results):
    results.append({'submission_a': 'S004', 'submission_b': 'S005', 'similarity': 100.0,
                    'intersection_count': 0, 'union_count': 0})
    rows = build_report_rows(submissions, results)
    assert len(rows) == 4
    assert rows[0]['Similarity (%)'] == '90.00'
    assert rows[-1]['Rank'] == ''
    assert rows[-1]['Similarity (%)'] == '100.00'
    assert rows[-1]['Status'] == 'Not meaningfully comparable'


def test_unknown_filename_stays_blank(results):
    row = build_report_rows([], results)[0]
    assert row['Submission A ID'] == 'S001'
    assert row['Submission A Filename'] == ''


def test_csv_quotes_commas_and_unicode(submissions, results):
    submissions[0]['filename'] = 'طالب,"one".cpp'
    row = read_csv(create_csv(build_report_rows(submissions, results)))[0]
    assert row['Submission A Filename'] == 'طالب,"one".cpp'


@pytest.mark.parametrize('name', ['=1+1.cpp', '+abc.cpp', '-abc.cpp', '@abc.cpp', '  =abc.cpp', '\tfoo.cpp'])
def test_spreadsheet_formula_protection(submissions, results, name):
    submissions[0]['filename'] = name
    row = read_csv(create_csv(build_report_rows(submissions, results)))[0]
    assert row['Submission A Filename'] == "'" + name


@pytest.mark.parametrize('change', [
    {'similarity': float('nan')},
    {'similarity': 101},
    {'intersection_count': 51},
    {'union_count': -1},
    {'submission_a': 'S003'},
    {'submission_b': None},
])
def test_invalid_result_rejected(submissions, results, change):
    results[0].update(change)
    with pytest.raises(ValueError):
        build_report_rows(submissions, results)
