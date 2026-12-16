// 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element — BRUTE FORCE (try every replacement)
// https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
// Idea: try replacing every element in turn. The best new value is always one of its neighbours
//   (copy the left one to join the run on the left, or the right one to join the run on the right).
//   After each try, scan the whole array for the longest non-decreasing run.
//   n tries, and each try scans n elements: n times n steps.
// Time: O(n^2)   Space: O(n) for the copy
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
    int longestRun(const vector<int>& a) {
        int best = 1, cur = 1;
        for (size_t i = 1; i < a.size(); i++) {
            cur = a[i] >= a[i - 1] ? cur + 1 : 1;
            best = max(best, cur);
        }
        return best;
    }
public:
    int longestSubarray(vector<int>& nums) {
        int n = nums.size();
        int best = longestRun(nums);                       // no replacement at all
        for (int i = 0; i < n; i++)                        // try replacing nums[i]
            for (int j : {i - 1, i + 1})                   // ...with a neighbour's value
                if (j >= 0 && j < n) {
                    vector<int> a = nums;
                    a[i] = nums[j];
                    best = max(best, longestRun(a));       // scan the whole array again
                }
        return best;
    }
};

int main() { // test harness: T cases of "n" + n numbers; prints the answer per case
    int t; cin >> t;
    while (t--) {
        int n; cin >> n;
        vector<int> nums(n);
        for (auto& x : nums) cin >> x;
        cout << Solution().longestSubarray(nums) << "\n";
    }
}
