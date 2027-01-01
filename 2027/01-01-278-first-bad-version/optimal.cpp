// 278. First Bad Version — OPTIMAL (Binary Search)
// https://leetcode.com/problems/first-bad-version/
// Idea: all the good versions come first, then all the bad ones. So one check in the middle rules out half of them:
//   middle is good -> the answer is after it, middle is bad -> the answer is the middle or something before it.
// Time: O(log n)   Space: O(1)
#include <iostream>
using namespace std;

int firstBad = 1; // test stand-in: LeetCode hides this and gives you isBadVersion()
bool isBadVersion(int version) { return version >= firstBad; }

class Solution {
public:
    int firstBadVersion(int n) {
        int low = 1, high = n;                         // the answer is always between low and high
        while (low < high) {
            int mid = low + (high - low) / 2;          // not (low + high) / 2: that can overflow
            if (isBadVersion(mid)) high = mid;         // mid itself could be the first bad one, so keep it
            else low = mid + 1;                        // mid and everything before it is good
        }
        return low;                                    // low and high meet at the first bad version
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
