import pytest
from app.components.performance import summarize_performance


def run(mode="sequential", seconds=12, processes=1, threads=1, **changes):
    row = dict(dataset_id="test", timing_scope="comparison", submission_count=100,
               mode=mode, processes=processes, threads_per_process=threads,
               execution_time_seconds=seconds)
    row.update(changes)
    return row


def test_empty():
    assert summarize_performance([]) == []


def test_baseline():
    row, = summarize_performance([run()])
    assert row['speedup'] == 1 and row['efficiency_percent'] == 100
    assert row['comparison_pairs'] == 4950


def test_openmp():
    _, row = summarize_performance([run(), run('openmp', 4, 1, 4)])
    assert row['speedup'] == 3 and row['efficiency_percent'] == 75


def test_mpi():
    _, row = summarize_performance([run(), run('mpi', 4.8, 4, 1)])
    assert row['speedup'] == pytest.approx(2.5)
    assert row['efficiency_percent'] == pytest.approx(62.5)


def test_hybrid():
    _, row = summarize_performance([run(), run('hybrid', 2.4, 2, 4)])
    assert row['workers'] == 8 and row['speedup'] == 5
    assert row['efficiency_percent'] == 62.5


def test_repeated_runs_use_median():
    base, parallel = summarize_performance([run(seconds=x) for x in [9, 12, 60]] +
                                            [run('openmp', x, 1, 4) for x in [3, 4, 5]])
    assert base['execution_time_seconds'] == 12 and parallel['runs'] == 3
    assert parallel['speedup'] == 3


def test_missing_baseline():
    row, = summarize_performance([run('openmp', 4, 1, 4)])
    assert row['speedup'] is None and row['efficiency_percent'] is None


def test_datasets_not_mixed():
    rows = summarize_performance([run(), run('openmp', 4, 1, 4, dataset_id='other')])
    assert next(r for r in rows if r['mode']=='openmp')['speedup'] is None


def test_scopes_not_mixed():
    rows = summarize_performance([run(), run('openmp', 4, 1, 4, timing_scope='end-to-end')])
    assert next(r for r in rows if r['mode']=='openmp')['speedup'] is None


def test_distinct_configurations():
    rows = summarize_performance([run(), run('openmp', 6, 1, 2), run('openmp', 4, 1, 4)])
    assert len(rows) == 3


def test_superlinear_not_clipped():
    _, row = summarize_performance([run(), run('openmp', 2, 1, 4)])
    assert row['efficiency_percent'] == 150


def test_slower_parallel():
    _, row = summarize_performance([run(), run('mpi', 24, 2, 1)])
    assert row['speedup'] == 0.5 and row['efficiency_percent'] == 25


@pytest.mark.parametrize('seconds', [0, -1, float('inf'), float('nan'), True, '12'])
def test_bad_time(seconds):
    with pytest.raises(ValueError):
        summarize_performance([run(seconds=seconds)])


@pytest.mark.parametrize('row', [run('unknown'), run('sequential', 1, 2, 1),
                                  run('openmp', 1, 2, 4), run('mpi', 1, 2, 2),
                                  run('hybrid', 1, 0, 4), run('hybrid', 1, 2, True),
                                  run(submission_count=1), run(dataset_id=''), run(timing_scope='')])
def test_invalid_configuration(row):
    with pytest.raises(ValueError):
        summarize_performance([row])


def test_conflicting_dataset_sizes():
    with pytest.raises(ValueError):
        summarize_performance([run(), run(submission_count=5)])


def test_missing_field():
    row = run()
    del row['mode']
    with pytest.raises(ValueError):
        summarize_performance([row])
