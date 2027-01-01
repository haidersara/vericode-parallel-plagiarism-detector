
#include "../src/comparison.h"

#include <iostream>
#include <cassert>
#include <cmath>
#include <set>

using namespace std;

bool resultsMatch(
    const vector<ComparisonResult>& expected,
    const vector<ComparisonResult>& actual
) {
    if (expected.size() != actual.size()) {
        return false;
    }

    for (size_t i = 0; i < expected.size(); i++) {

        if (expected[i].submissionA != actual[i].submissionA ||
            expected[i].submissionB != actual[i].submissionB ||
            expected[i].intersectionCount != actual[i].intersectionCount ||
            expected[i].unionCount != actual[i].unionCount ||
            expected[i].reviewRequired != actual[i].reviewRequired ||
            abs(expected[i].similarity - actual[i].similarity) > 0.000001) {
            return false;
        }
    }

    return true;
}

int main() {

    vector<Submission> submissions(8);

    for (int i = 0; i < 8; i++) {

        submissions[i].id = "S00" + to_string(i + 1);

        submissions[i].fiveGrams = {
            "G1", "G2", "G3", "G4"
        };
    }

    // Different submission sets
    submissions[1].fiveGrams = {
        "G1", "G2", "G3"
    };

    submissions[2].fiveGrams = {
        "G5", "G6", "G7"
    };

    submissions[3].fiveGrams = {};

    submissions[3].reviewRequired = true;

    submissions[4].fiveGrams = {
        "G1", "G2", "G5"
    };

    // Sequential baseline
    auto sequential = compareSequential(submissions);

    const int expectedPairs = 8 * 7 / 2;

    assert(sequential.size() == expectedPairs);

    // Test both scheduling strategies
    int threadCounts[] = {1, 2, 4};

    for (int threads : threadCounts) {

        auto staticResults = compareOpenMP(
            submissions,
            threads,
            SchedulePolicy::Static
        );

        auto dynamicResults = compareOpenMP(
            submissions,
            threads,
            SchedulePolicy::Dynamic
        );

        assert(resultsMatch(sequential, staticResults));
        assert(resultsMatch(sequential, dynamicResults));

        cout << "Threads: " << threads
             << " | Static: PASSED"
             << " | Dynamic: PASSED" << endl;
    }

    // Verify every pair is unique
    set<pair<string, string>> uniquePairs;

    for (const auto& result : sequential) {

        auto inserted = uniquePairs.insert({
            result.submissionA,
            result.submissionB
        });

        assert(inserted.second);
    }

    assert(uniquePairs.size() == expectedPairs);

    cout << "\nExpected pairs: " << expectedPairs << endl;
    cout << "Unique pairs: " << uniquePairs.size() << endl;
    cout << "\nAll OpenMP scheduling tests passed!" << endl;

    return 0;
}
