
#ifndef COMPARISON_H
#define COMPARISON_H

#include <string>
#include <vector>
#include <unordered_set>

// Available OpenMP scheduling strategies
enum class SchedulePolicy {
    Static,
    Dynamic
};

// Stores prepared data for one submission
struct Submission {
    std::string id;
    std::unordered_set<std::string> fiveGrams;
    bool reviewRequired = false;
};

// Stores the result of comparing two submissions
struct ComparisonResult {
    std::string submissionA;
    std::string submissionB;

    int intersectionCount = 0;
    int unionCount = 0;

    double similarity = 0.0;
    bool reviewRequired = false;

    std::vector<std::string> matchingFiveGrams;
};

// Calculate Jaccard similarity
ComparisonResult calculateSimilarity(
    const Submission& A,
    const Submission& B
);

// Sequential comparison
std::vector<ComparisonResult> compareSequential(
    const std::vector<Submission>& submissions
);

// OpenMP comparison with selectable scheduling
std::vector<ComparisonResult> compareOpenMP(
    const std::vector<Submission>& submissions,
    int threadCount,
    SchedulePolicy policy = SchedulePolicy::Dynamic
);

#endif
