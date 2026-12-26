import copy
import itertools
import pytest
from app.components.system_validation import MODES, validate_bundle, main


def row(a='A', b='B', i=3, u=5, s=60):
    return dict(submission_a=a, submission_b=b, intersection_count=i,
                union_count=u, similarity=s)


def bundle(rows=None):
    return {'submission_ids': ['A', 'B'],
            'modes': {m: copy.deepcopy([row()] if rows is None else rows) for m in MODES}}


def test_all_modes_agree():
    report = validate_bundle(bundle())
    assert report['status'] == 'PASS'
    assert len(report['cross_mode_checks']) == 6
    assert report['expected_pairs'] == 1


def test_missing_modes_are_pending():
    data = bundle()
    del data['modes']['mpi']
    assert validate_bundle(data)['status'] == 'PENDING'
    assert validate_bundle(data)['modes']['mpi']['status'] == 'PENDING'


def test_no_modes_is_pending():
    assert validate_bundle({'submission_ids': ['A', 'B'], 'modes': {}})['status'] == 'PENDING'


def test_missing_pairs():
    data = bundle()
    data['modes']['mpi'] = []
    report = validate_bundle(data)
    assert report['status'] == 'FAIL'
    assert 'Missing 1 pair' in report['modes']['mpi']['errors'][0]


def test_reversed_pairs_are_equivalent():
    data = bundle()
    data['modes']['mpi'] = [row('B', 'A')]
    assert validate_bundle(data)['status'] == 'PASS'


def test_reversed_duplicate_detected():
    data = bundle([row(), row('B', 'A')])
    assert any('duplicate pair' in e for e in validate_bundle(data)['modes']['mpi']['errors'])


def test_unexpected_pair():
    assert validate_bundle(bundle([row('A', 'C')]))['status'] == 'FAIL'


def test_self_pair():
    assert validate_bundle(bundle([row('A', 'A')]))['status'] == 'FAIL'


@pytest.mark.parametrize('changes', [
    {'intersection_count': -1}, {'intersection_count': 6}, {'union_count': 0},
    {'intersection_count': True}, {'union_count': 5.0}, {'similarity': float('nan')},
    {'similarity': float('inf')}, {'similarity': -1}, {'similarity': 101},
    {'similarity': '60'}, {'similarity': True}, {'submission_a': []},
])
def test_invalid_records(changes):
    result = row()
    result.update(changes)
    assert validate_bundle(bundle([result]))['status'] == 'FAIL'


def test_missing_field():
    result = row()
    del result['union_count']
    assert validate_bundle(bundle([result]))['status'] == 'FAIL'


def test_wrong_formula_even_if_modes_agree():
    report = validate_bundle(bundle([row(s=61)]))
    assert report['status'] == 'FAIL'
    assert 'Jaccard mismatch' in report['modes']['mpi']['errors'][0]


def test_counts_differ_even_when_scores_agree():
    data = bundle()
    data['modes']['mpi'] = [row(i=6, u=10)]
    assert validate_bundle(data)['status'] == 'FAIL'


def test_rounding_allowed():
    assert validate_bundle(bundle([row(i=1, u=3, s=33.33)]))['status'] == 'PASS'


def test_empty_sets_convention():
    report = validate_bundle(bundle([row(i=0, u=0, s=100)]))
    assert report['status'] == 'PASS'
    assert report['modes']['sequential']['non_comparable_pairs'] == 1


def test_empty_sets_wrong_score():
    assert validate_bundle(bundle([row(i=0, u=0, s=0)]))['status'] == 'FAIL'


def test_disjoint_sets():
    assert validate_bundle(bundle([row(i=0, u=5, s=0)]))['status'] == 'PASS'


def test_identical_sets():
    assert validate_bundle(bundle([row(i=5, u=5, s=100)]))['status'] == 'PASS'


def test_reference_counts_independent_of_engine():
    data = bundle([row(i=1, u=2, s=50)])
    g = ['int', 'IDENTIFIER', '=', 'NUMBER', ';']
    h = ['return', 'NUMBER', ';', '}', ';']
    data['reference_five_grams'] = {'A': [g, g, h], 'B': [g]}
    report = validate_bundle(data)
    assert report['status'] == 'PASS'
    assert report['reference_counts_checked']
    data['modes'] = bundle([row(i=2, u=4, s=50)])['modes']
    assert validate_bundle(data)['status'] == 'FAIL'


def test_reference_invalid():
    data = bundle()
    data['reference_five_grams'] = {'A': [], 'B': [['one']]}
    with pytest.raises(ValueError):
        validate_bundle(data)


@pytest.mark.parametrize('ids', [[], ['A'], ['A', 'A'], ['A', None]])
def test_invalid_dataset(ids):
    with pytest.raises(ValueError):
        validate_bundle({'submission_ids': ids, 'modes': {}})


def test_unknown_mode():
    data = bundle()
    data['modes']['typo'] = []
    with pytest.raises(ValueError):
        validate_bundle(data)


def test_large_dataset():
    ids = [f'S{i:03d}' for i in range(100)]
    rows = [row(a, b, 1, 2, 50) for a, b in itertools.combinations(ids, 2)]
    report = validate_bundle({'submission_ids': ids, 'modes': {m: rows for m in MODES}})
    assert report['status'] == 'PASS'
    assert report['expected_pairs'] == 4950


def test_malformed_mode():
    data = bundle()
    data['modes']['hybrid'] = None
    assert validate_bundle(data)['status'] == 'FAIL'


def test_cli_sample(capsys):
    from pathlib import Path
    path = Path(__file__).parent / 'fixtures/validation/synthetic_outputs.json'
    assert main([str(path)]) == 0
    assert '"status": "PASS"' in capsys.readouterr().out
