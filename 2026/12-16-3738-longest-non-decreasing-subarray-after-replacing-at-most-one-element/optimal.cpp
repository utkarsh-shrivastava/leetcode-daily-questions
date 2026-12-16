// 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element — OPTIMAL (prefix & suffix arrays)
// https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
// Idea: left[i] = length of the non-decreasing run that ENDS at i, right[i] = the run that STARTS at i.
//   Replacing nums[i] can glue the run ending at i-1 to the run starting at i+1, if nums[i-1] <= nums[i+1]:
//   that gives left[i-1] + 1 + right[i+1]. If they can't be glued, it still extends one side by one.
// Time: O(n)   Space: O(n)
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int n = nums.size();
        vector<int> left(n, 1), right(n, 1);
        for (int i = 1; i < n; i++)                        // run ending at i
            if (nums[i] >= nums[i - 1]) left[i] = left[i - 1] + 1;
        for (int i = n - 2; i >= 0; i--)                   // run starting at i
            if (nums[i] <= nums[i + 1]) right[i] = right[i + 1] + 1;
        int best = *max_element(left.begin(), left.end()); // no replacement
        for (int i = 0; i < n; i++) {                      // replace nums[i]
            if (i > 0) best = max(best, left[i - 1] + 1);          // extend the run on the left
            if (i < n - 1) best = max(best, right[i + 1] + 1);     // extend the run on the right
            if (i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1])
                best = max(best, left[i - 1] + 1 + right[i + 1]);  // glue both runs together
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
