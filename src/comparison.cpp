
#include "comparison.h"

#include <algorithm>
#include <omp.h>

// ==========================================
// FUNCTION 1: Calculate Jaccard Similarity
// ==========================================

ComparisonResult calculateSimilarity(
    const Submission& A,
    const Submission& B
) {
    ComparisonResult result;

    result.submissionA = A.id;
    result.submissionB = B.id;

    result.reviewRequired =
        A.reviewRequired || B.reviewRequired;

    // Calculate intersection
    for (const auto& gram : A.fiveGrams) {
        if (B.fiveGrams.count(gram)) {
            result.intersectionCount++;
            result.matchingFiveGrams.push_back(gram);
        }
    }

    // Calculate union
    result.unionCount =
        static_cast<int>(A.fiveGrams.size()) +
        static_cast<int>(B.fiveGrams.size()) -
        result.intersectionCount;

    // Handle empty union
    if (result.unionCount == 0) {
        result.similarity = 0.0;
        result.reviewRequired = true;
        return result;
    }

    // Calculate Jaccard percentage
    result.similarity =
        (static_cast<double>(result.intersectionCount) /
         result.unionCount) * 100.0;

    return result;
}

// ==========================================
// FUNCTION 2: Sequential Comparison
// ==========================================

std::vector<ComparisonResult> compareSequential(
    const std::vector<Submission>& submissions
) {
    std::vector<ComparisonResult> results;

    const int n = static_cast<int>(submissions.size());

    const int expectedPairs = n * (n - 1) / 2;
    results.reserve(expectedPairs);

    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {

            results.push_back(
                calculateSimilarity(
                    submissions[i],
                    submissions[j]
                )
            );
        }
    }

    return results;
}

// ==========================================
// FUNCTION 3: OpenMP Parallel Comparison
// ==========================================

std::vector<ComparisonResult> compareOpenMP(
    const std::vector<Submission>& submissions,
    int threadCount,
    SchedulePolicy policy
) {
    const int n = static_cast<int>(submissions.size());

    // Generate all unique pairs
    std::vector<std::pair<int, int>> pairs;

    pairs.reserve(n * (n - 1) / 2);

    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            pairs.push_back({i, j});
        }
    }

    // Preallocate result storage
    std::vector<ComparisonResult> results(pairs.size());

    // Select thread count
    const int threads = threadCount > 0
        ? threadCount
        : omp_get_max_threads();

    const int pairCount = static_cast<int>(pairs.size());

    if (policy == SchedulePolicy::Static) {

        // Static scheduling
        #pragma omp parallel for schedule(static) num_threads(threads)
        for (int k = 0; k < pairCount; k++) {

            const int i = pairs[k].first;
            const int j = pairs[k].second;

            results[k] = calculateSimilarity(
                submissions[i],
                submissions[j]
            );
        }

    } else {

        // Dynamic scheduling
        #pragma omp parallel for schedule(dynamic) num_threads(threads)
        for (int k = 0; k < pairCount; k++) {

            const int i = pairs[k].first;
            const int j = pairs[k].second;

            results[k] = calculateSimilarity(
                submissions[i],
                submissions[j]
            );
        }
    }

    return results;
}
