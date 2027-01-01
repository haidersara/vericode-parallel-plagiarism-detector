
#include "../src/comparison.h"

#include <iostream>
#include <cassert>
#include <cmath>
#include <set>

using namespace std;

int main() {

    // TEST 1: Identical five-gram sets

    Submission A, B;

    A.id = "S001";
    B.id = "S002";

    A.fiveGrams = {"G1", "G2", "G3"};
    B.fiveGrams = {"G1", "G2", "G3"};

    ComparisonResult result1 = calculateSimilarity(A, B);

    cout << "Test 1 - Identical Sets: "
         << result1.similarity << "%" << endl;

    assert(result1.similarity == 100.0);


    // TEST 2: Completely different sets

    Submission C, D;

    C.id = "S003";
    D.id = "S004";

    C.fiveGrams = {"G1", "G2"};
    D.fiveGrams = {"G3", "G4"};

    ComparisonResult result2 = calculateSimilarity(C, D);

    cout << "Test 2 - Different Sets: "
         << result2.similarity << "%" << endl;

    assert(result2.similarity == 0.0);


    // TEST 3: Partially matching sets

    Submission E, F;

    E.id = "S005";
    F.id = "S006";

    E.fiveGrams = {"G1", "G2", "G3"};
    F.fiveGrams = {"G1", "G2", "G4"};

    ComparisonResult result3 = calculateSimilarity(E, F);

    cout << "Test 3 - Partial Similarity: "
         << result3.similarity << "%" << endl;

    assert(abs(result3.similarity - 50.0) < 0.0001);


    // TEST 4: Both sets empty

    Submission G, H;

    G.id = "S007";
    H.id = "S008";

    ComparisonResult result4 = calculateSimilarity(G, H);

    cout << "Test 4 - Empty Sets: "
         << result4.similarity << "%" << endl;

    assert(result4.similarity == 0.0);
    assert(result4.reviewRequired == true);


    // TEST 5: Generate all unique submission pairs

    vector<Submission> submissions(5);

    for (int i = 0; i < 5; i++) {

        submissions[i].id =
            "S00" + to_string(i + 1);

        submissions[i].fiveGrams = {
            "G1", "G2", "G3"
        };
    }

    vector<ComparisonResult> pairResults =
        compareSequential(submissions);

    cout << "Test 5 - Unique Pairs: "
         << pairResults.size() << endl;

    // Five submissions should generate ten pairs
    assert(pairResults.size() == 10);

    // Verify that no pair is duplicated
    set<pair<string, string>> uniquePairs;

    for (const auto& result : pairResults) {

        uniquePairs.insert({
            result.submissionA,
            result.submissionB
        });
    }

    assert(uniquePairs.size() == 10);

    cout << "All 10 unique pairs generated successfully!"
         << endl;


    // Final result

    cout << "\nAll tests passed successfully!" << endl;

    return 0;
}
