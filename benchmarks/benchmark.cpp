
#include "../src/comparison.h"

#include <iostream>
#include <vector>
#include <string>
#include <chrono>
#include <fstream>
#include <iomanip>
#include <cmath>
#include <algorithm>

using namespace std;
using namespace chrono;

// Generate sample submissions
vector<Submission> generateSubmissions(int count) {

    vector<Submission> submissions;

    for (int i = 0; i < count; i++) {

        Submission s;
        s.id = "S" + to_string(i + 1);

        for (int j = 0; j < 500; j++) {

            int gramNumber = (j + i * 100) % 2000;

            s.fiveGrams.insert(
                "GRAM_" + to_string(gramNumber)
            );
        }

        submissions.push_back(s);
    }

    return submissions;
}

// Calculate median execution time
double calculateMedian(vector<double> times) {

    sort(times.begin(), times.end());

    size_t n = times.size();

    if (n % 2 == 1) {
        return times[n / 2];
    }

    return (times[n / 2 - 1] + times[n / 2]) / 2.0;
}

// Measure execution time
template <typename Function>
double measureTime(Function function) {

    auto start = high_resolution_clock::now();

    function();

    auto stop = high_resolution_clock::now();

    duration<double> elapsed = stop - start;

    return elapsed.count();
}

// Verify sequential and parallel results
bool resultsMatch(
    const vector<ComparisonResult>& sequential,
    const vector<ComparisonResult>& parallel
) {

    if (sequential.size() != parallel.size()) {
        return false;
    }

    for (size_t i = 0; i < sequential.size(); i++) {

        if (
            sequential[i].submissionA != parallel[i].submissionA ||
            sequential[i].submissionB != parallel[i].submissionB ||
            sequential[i].intersectionCount != parallel[i].intersectionCount ||
            sequential[i].unionCount != parallel[i].unionCount ||
            sequential[i].reviewRequired != parallel[i].reviewRequired ||
            abs(sequential[i].similarity - parallel[i].similarity) > 0.000001
        ) {
            return false;
        }
    }

    return true;
}

int main() {

    cout << "====================================\n";
    cout << " VERICODE PERFORMANCE BENCHMARK\n";
    cout << "====================================\n";

    const int numberOfSubmissions = 150;
    const int repetitions = 5;

    vector<Submission> submissions =
        generateSubmissions(numberOfSubmissions);

    int expectedPairs =
        numberOfSubmissions * (numberOfSubmissions - 1) / 2;

    cout << "\nNumber of submissions: "
         << numberOfSubmissions << endl;

    cout << "Expected comparison pairs: "
         << expectedPairs << endl;

    // Warm-up sequential execution
    vector<ComparisonResult> sequentialResults;

    sequentialResults = compareSequential(submissions);

    if (sequentialResults.size() != expectedPairs) {
        cerr << "Sequential pair count mismatch!\n";
        return 1;
    }

    // Warm up OpenMP configurations
    int threadCounts[] = {1, 2, 4};

    for (int threads : threadCounts) {
        compareOpenMP(submissions, threads);
    }

    cout << "\nWarm-up completed.\n";
    cout << "Repeating each benchmark "
         << repetitions << " times.\n";

    // Sequential benchmark
    vector<double> sequentialTimes;

    for (int r = 0; r < repetitions; r++) {

        double elapsed = measureTime([&]() {
            sequentialResults = compareSequential(submissions);
        });

        sequentialTimes.push_back(elapsed);
    }

    double sequentialTime =
        calculateMedian(sequentialTimes);

    cout << "\nSequential median time: "
         << sequentialTime << " seconds\n";

    // Create CSV
    ofstream file("benchmarks/results.csv");

    if (!file.is_open()) {
        cerr << "Could not create results.csv\n";
        return 1;
    }

    file << "Mode,Threads,Repetitions,Median_Time,Speedup,Efficiency\n";

    file << fixed << setprecision(6);

    file << "Sequential,1,"
         << repetitions << ","
         << sequentialTime
         << ",1.000000,1.000000\n";

    // OpenMP benchmarks
    for (int threads : threadCounts) {

        vector<double> parallelTimes;

        vector<ComparisonResult> parallelResults;

        for (int r = 0; r < repetitions; r++) {

            double elapsed = measureTime([&]() {

                parallelResults =
                    compareOpenMP(submissions, threads);

            });

            if (!resultsMatch(sequentialResults, parallelResults)) {

                cerr << "Sequential and OpenMP results do not match!\n";
                return 1;
            }

            parallelTimes.push_back(elapsed);
        }

        double parallelTime =
            calculateMedian(parallelTimes);

        double speedup =
            sequentialTime / parallelTime;

        double efficiency =
            speedup / threads;

        cout << "\nOpenMP with " << threads << " threads\n";

        cout << "Median execution time: "
             << parallelTime << " seconds\n";

        cout << "Speedup: "
             << speedup << "x\n";

        cout << "Efficiency: "
             << efficiency * 100 << "%\n";

        cout << "Sequential/OpenMP comparison: PASSED\n";

        file << "OpenMP,"
             << threads << ","
             << repetitions << ","
             << parallelTime << ","
             << speedup << ","
             << efficiency << "\n";
    }

    file.close();

    cout << "\n====================================\n";
    cout << " BENCHMARKING COMPLETED\n";
    cout << "====================================\n";

    cout << "All sequential and OpenMP results match.\n";
    cout << "Measurements saved in benchmarks/results.csv\n";

    return 0;
}
