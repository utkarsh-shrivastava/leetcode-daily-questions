// 278. First Bad Version — BRUTE FORCE (check every version in order)
// https://leetcode.com/problems/first-bad-version/
// Idea: start at version 1 and check them one by one. The first one that is bad is the answer.
// Time: O(n)   Space: O(1)
#include <iostream>
using namespace std;

int firstBad = 1; // test stand-in: LeetCode hides this and gives you isBadVersion()
bool isBadVersion(int version) { return version >= firstBad; }

class Solution {
public:
    int firstBadVersion(int n) {
        for (int version = 1; version < n; version++) { // one by one, from the start
            if (isBadVersion(version)) return version; // the first bad one we meet
        }
        return n;                                      // all the others are good, so it's the last one
    }
};

int main() { // test harness: T, then T lines "n bad"; prints one answer per line
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n >> firstBad;
        cout << Solution().firstBadVersion(n) << "\n";
    }
}
