
import pytest

from app.components.input_handler import calculate_pairs
from app.components.results import (
    rank_results,
    filter_results
)


@pytest.fixture
def sample_results():
    return [
        {
            "submission_a": "student2.cpp",
            "submission_b": "student3.cpp",
            "similarity": 30.0,
            "intersection_count": 15,
            "union_count": 50
        },
        {
            "submission_a": "student1.cpp",
            "submission_b": "student2.cpp",
            "similarity": 90.0,
            "intersection_count": 45,
            "union_count": 50
        },
        {
            "submission_a": "student1.cpp",
            "submission_b": "student3.cpp",
            "similarity": 60.0,
            "intersection_count": 30,
            "union_count": 50
        }
    ]


# Test comparison pair calculation

def test_zero_submissions():
    assert calculate_pairs(0) == 0


def test_single_submission():
    assert calculate_pairs(1) == 0


def test_two_submissions():
    assert calculate_pairs(2) == 1


def test_three_submissions():
    assert calculate_pairs(3) == 3


def test_large_dataset():
    assert calculate_pairs(100) == 4950


# Test result ranking

def test_rank_results(sample_results):
    ranked = rank_results(sample_results)

    scores = [r["similarity"] for r in ranked]

    assert scores == [90.0, 60.0, 30.0]


def test_empty_results():
    assert rank_results([]) == []


def test_ranking_preserves_results(sample_results):
    assert len(rank_results(sample_results)) == 3


def test_non_comparable_results(sample_results):
    sample_results.append({
        "submission_a": "student4.cpp",
        "submission_b": "student5.cpp",
        "similarity": 100.0,
        "intersection_count": 0,
        "union_count": 0
    })

    ranked = rank_results(sample_results)

    assert len(ranked) == 3
    assert all(r["union_count"] > 0 for r in ranked)


# Test similarity threshold filtering

def test_zero_threshold(sample_results):
    assert len(filter_results(sample_results, 0)) == 3


def test_fifty_threshold(sample_results):
    assert len(filter_results(sample_results, 50)) == 2


def test_seventy_threshold(sample_results):
    filtered = filter_results(sample_results, 70)

    assert len(filtered) == 1
    assert filtered[0]["similarity"] == 90.0


def test_hundred_threshold(sample_results):
    assert filter_results(sample_results, 100) == []


def test_threshold_boundary(sample_results):
    filtered = filter_results(sample_results, 60)

    assert len(filtered) == 2


def test_empty_filter():
    assert filter_results([], 50) == []


def test_combined_ranking_and_filtering(sample_results):
    ranked = rank_results(sample_results)
    filtered = filter_results(ranked, 50)

    scores = [r["similarity"] for r in filtered]

    assert scores == [90.0, 60.0]
