"""Validate comparison outputs without running or modifying detection engines."""
import argparse
import itertools
import json
import math
from pathlib import Path

MODES = ('sequential', 'openmp', 'mpi', 'hybrid')
SCORE_TOLERANCE = 0.005001  # percentage points; permits rounding to 2 decimals


def _ids(values):
    if not isinstance(values, list) or len(values) < 2:
        raise ValueError('submission_ids must contain at least two IDs.')
    if any(not isinstance(v, str) or not v.strip() for v in values):
        raise ValueError('Submission IDs must be nonempty strings.')
    if len(set(values)) != len(values):
        raise ValueError('Submission IDs must be unique.')
    return values


def _score(intersection, union):
    return 100 * intersection / union if union else 100.0


def _close(a, b):
    return math.isclose(a, b, rel_tol=0, abs_tol=SCORE_TOLERANCE)


def _reference_counts(grams, ids, expected):
    if not isinstance(grams, dict) or set(grams) != set(ids):
        raise ValueError('reference_five_grams must contain exactly the submission IDs.')
    sets = {}
    for sid, values in grams.items():
        if not isinstance(values, list):
            raise ValueError('Reference five-grams must be lists.')
        if any(not isinstance(g, list) or len(g) != 5 or
               any(not isinstance(t, str) for t in g) for g in values):
            raise ValueError('Each reference five-gram must contain five string tokens.')
        sets[sid] = {tuple(g) for g in values}
    return {pair: (len(sets[pair[0]] & sets[pair[1]]),
                   len(sets[pair[0]] | sets[pair[1]])) for pair in expected}


def _validate_mode(rows, expected, reference):
    errors, indexed, seen = [], {}, set()
    if not isinstance(rows, list):
        return ['Mode output must be a list of comparison records.'], indexed, seen
    for number, row in enumerate(rows, 1):
        prefix = f'Row {number}'
        if not isinstance(row, dict):
            errors.append(f'{prefix}: expected an object.')
            continue
        a, b = row.get('submission_a'), row.get('submission_b')
        if not isinstance(a, str) or not isinstance(b, str) or a == b:
            errors.append(f'{prefix}: invalid or identical submission IDs.')
            continue
        pair = tuple(sorted((a, b)))
        if pair not in expected:
            errors.append(f'{prefix}: unexpected pair {pair!r}.')
            continue
        if pair in seen:
            errors.append(f'{prefix}: duplicate pair {pair!r}.')
            continue
        seen.add(pair)
        i, u, s = (row.get(k) for k in ('intersection_count', 'union_count', 'similarity'))
        if type(i) is not int or type(u) is not int or not 0 <= i <= u:
            errors.append(f'{prefix}: invalid intersection or union count.')
            continue
        if type(s) not in (int, float) or not 0 <= s <= 100 or not math.isfinite(s):
            errors.append(f'{prefix}: invalid similarity percentage.')
            continue
        if not _close(s, _score(i, u)):
            errors.append(f'{prefix}: Jaccard mismatch for {pair!r}; expected {_score(i, u):.6f}%, got {s}%.')
        if reference is not None and (i, u) != reference[pair]:
            errors.append(f'{prefix}: reference count mismatch for {pair!r}; expected {reference[pair]}, got {(i, u)}.')
        indexed[pair] = (i, u, s)
    missing = expected - seen
    if missing:
        errors.append(f'Missing {len(missing)} pair(s); examples: {sorted(missing)[:5]!r}.')
    return errors, indexed, seen


def validate_bundle(bundle):
    """Return explicit PASS/FAIL/PENDING results for one dataset's engine outputs."""
    if not isinstance(bundle, dict):
        raise ValueError('Input must be a JSON object.')
    ids = _ids(bundle.get('submission_ids'))
    outputs = bundle.get('modes')
    if not isinstance(outputs, dict) or set(outputs) - set(MODES):
        raise ValueError('modes must be an object using only sequential, openmp, mpi, hybrid.')
    expected = set(itertools.combinations(sorted(ids), 2))
    reference = (_reference_counts(bundle['reference_five_grams'], ids, expected)
                 if 'reference_five_grams' in bundle else None)
    mode_reports, indexes = {}, {}
    for mode in MODES:
        if mode not in outputs:
            mode_reports[mode] = {'status': 'PENDING', 'observed_pairs': None,
                                  'non_comparable_pairs': None, 'errors': []}
            continue
        errors, indexed, seen = _validate_mode(outputs[mode], expected, reference)
        indexes[mode] = indexed
        mode_reports[mode] = {'status': 'FAIL' if errors else 'PASS',
                              'observed_pairs': len(seen),
                              'non_comparable_pairs': sum(u == 0 for _, u, _ in indexed.values()),
                              'errors': errors}
    checks = []
    # Check all available modes, not just the baseline; pair ordering is irrelevant.
    for a, b in itertools.combinations(indexes, 2):
        mismatches = []
        left, right = indexes[a], indexes[b]
        for pair in sorted(left.keys() | right.keys()):
            x, y = left.get(pair), right.get(pair)
            if x is None or y is None or x[:2] != y[:2] or not _close(x[2], y[2]):
                mismatches.append(pair)
        valid_modes = all(mode_reports[m]['status'] == 'PASS' for m in (a, b))
        checks.append({'mode_a': a, 'mode_b': b,
                       'status': 'PASS' if valid_modes and not mismatches else 'FAIL',
                       'mismatched_pairs': len(mismatches),
                       'examples': mismatches[:5]})
    statuses = [r['status'] for r in mode_reports.values()] + [r['status'] for r in checks]
    overall = 'FAIL' if 'FAIL' in statuses else ('PENDING' if 'PENDING' in statuses else 'PASS')
    return {'status': overall, 'expected_pairs': len(expected),
            'reference_counts_checked': reference is not None,
            'score_tolerance_percentage_points': SCORE_TOLERANCE,
            'modes': mode_reports, 'cross_mode_checks': checks}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bundle', type=Path, help='JSON bundle of results for one dataset')
    args = parser.parse_args(argv)
    try:
        report = validate_bundle(json.loads(args.bundle.read_text(encoding='utf-8')))
    except (OSError, ValueError) as exc:
        parser.exit(2, f'Invalid validation input: {exc}\n')
    print(json.dumps(report, indent=2))
    return {'PASS': 0, 'FAIL': 1, 'PENDING': 2}[report['status']]


if __name__ == '__main__':
    raise SystemExit(main())
