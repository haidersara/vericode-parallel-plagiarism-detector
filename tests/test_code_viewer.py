import pytest

from app.components.code_viewer import (
    get_available_results,
    normalize_matched_lines,
    render_source_html,
)


def test_normalize_valid_lines():
    assert normalize_matched_lines([3, 1, 3], 3) == {1, 3}


def test_no_matches_is_distinct_from_missing_mapping():
    assert normalize_matched_lines([], 3) == set()
    assert normalize_matched_lines(None, 3) is None


@pytest.mark.parametrize('values', [[0], [4], [-1], [1.5], ['2'], [True], '2'])
def test_invalid_line_mappings(values):
    assert normalize_matched_lines(values, 3) is None


def test_only_requested_original_lines_are_highlighted():
    html = render_source_html('int x;\nreturn x;\n}', {2})
    assert html.count('background:rgba(234,179,8,.22)') == 1
    assert '▸ 2</span>' in html
    assert '▸ 1</span>' not in html
    assert '▸ 3</span>' not in html


def test_missing_mappings_produce_no_highlights():
    html = render_source_html('int x;\nreturn x;')
    assert 'background:rgba(234,179,8,.22)' not in html
    assert '▸' not in html


def test_source_html_is_escaped():
    html = render_source_html('#include <iostream>\n<script>alert(1)</script>\n&')
    assert '&lt;iostream&gt;' in html
    assert '&lt;script&gt;' in html
    assert '<script>' not in html
    assert '&amp;' in html


def test_blank_lines_keep_original_numbers():
    html = render_source_html('int x;\n\nreturn x;', {3})
    assert '▸ 3</span>' in html


def test_only_results_for_loaded_distinct_submissions_are_available():
    submissions = [{'submission_id': 'a.cpp'}, {'submission_id': 'b.cpp'}]
    valid = {'submission_a': 'a.cpp', 'submission_b': 'b.cpp'}
    unknown = {'submission_a': 'a.cpp', 'submission_b': 'c.cpp'}
    same = {'submission_a': 'a.cpp', 'submission_b': 'a.cpp'}
    assert get_available_results(submissions, [valid, unknown, same]) == [valid]


def test_no_available_results():
    assert get_available_results([], []) == []
