// 2104. Sum of Subarray Ranges — BRUTE FORCE (every subarray)
// https://leetcode.com/problems/sum-of-subarray-ranges/
// Idea: try every subarray. Fix a start, stretch the end one step at a time, and keep the running largest and
//   smallest number. Each subarray adds largest minus smallest to the total.
// Time: O(n^2)   Space: O(1)
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        long long total = 0;
        for (size_t i = 0; i < nums.size(); i++) {         // every start
            int big = nums[i], small = nums[i];
            for (size_t j = i; j < nums.size(); j++) {     // stretch the end
                big = max(big, nums[j]);
                small = min(small, nums[j]);
                total += (long long) big - small;          // this subarray's range
            }
        }
        return total;
    }
};

int main() { // test harness: T cases of "n" + n numbers; prints one answer per line
    int t; cin >> t;
    while (t--) {
        int n; cin >> n;
        vector<int> nums(n);
        for (auto& x : nums) cin >> x;
        cout << Solution().subArrayRanges(nums) << "\n";
    }
}
