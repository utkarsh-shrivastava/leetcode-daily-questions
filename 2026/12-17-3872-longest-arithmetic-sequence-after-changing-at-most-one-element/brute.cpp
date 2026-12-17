// 3872. Longest Arithmetic Sequence After Changing At Most One Element — BRUTE FORCE (try every replacement)
// https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
// Idea: try replacing every element in turn. Only three new values are worth trying: continue the step of the two
//   numbers before it, continue the step of the two numbers after it, or sit exactly halfway between its neighbours.
//   After each try, scan the whole array for the longest arithmetic stretch (same step all the way).
//   About 3n tries, and each try scans n elements: n times n steps.
// Time: O(n^2)   Space: O(n) for the copy
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
    int longestStretch(const vector<int>& a) {
        int cur = min((int)a.size(), 2), best = cur;       // any two numbers are arithmetic
        for (size_t i = 2; i < a.size(); i++) {
            cur = a[i] - a[i - 1] == a[i - 1] - a[i - 2] ? cur + 1 : 2;
            best = max(best, cur);
        }
        return best;
    }
public:
    int longestArithmetic(vector<int>& nums) {
        int n = nums.size();
        int best = longestStretch(nums);                   // no replacement at all
        for (int i = 0; i < n; i++) {                      // try replacing nums[i]
            vector<int> values;
            if (i >= 2) values.push_back(2 * nums[i - 1] - nums[i - 2]);     // continue the step from the left
            if (i + 2 < n) values.push_back(2 * nums[i + 1] - nums[i + 2]);  // continue the step from the right
            if (i > 0 && i < n - 1 && (nums[i + 1] - nums[i - 1]) % 2 == 0)
                values.push_back((nums[i - 1] + nums[i + 1]) / 2);           // halfway between the neighbours
            for (int v : values) {
                vector<int> a = nums;
                a[i] = v;
                best = max(best, longestStretch(a));       // scan the whole array again
            }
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
        cout << Solution().longestArithmetic(nums) << "\n";
    }
}
