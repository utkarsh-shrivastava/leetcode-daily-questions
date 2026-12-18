// 3500. Minimum Cost to Divide Array Into Subarrays — BRUTE FORCE (try every way to cut)
// https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
// Idea: between every two neighbours we either cut or we don't, so there are 2^(n-1) ways to divide the array.
//   Try every one, price each piece straight from the formula (prefix of nums up to its end, plus k times its
//   order, times the sum of its costs) and keep the cheapest total.
// Time: O(2^n * n)   Space: O(1)
#include <algorithm>
#include <climits>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int n = nums.size();
        long long best = LLONG_MAX;
        for (long long mask = 0; mask < (1LL << (n - 1)); mask++) {  // bit j set = cut after index j
            long long total = 0, prefix = 0, pieceCost = 0;
            int order = 1;
            for (int r = 0; r < n; r++) {
                prefix += nums[r];                          // nums[0] + ... + nums[r]
                pieceCost += cost[r];
                if (r == n - 1 || ((mask >> r) & 1)) {      // a piece ends at r
                    total += (prefix + 1LL * k * order) * pieceCost;
                    order++;
                    pieceCost = 0;
                }
            }
            best = min(best, total);
        }
        return best;
    }
};

int main() { // test harness: T cases of "n k" + nums + cost; prints the answer per case
    int t; cin >> t;
    while (t--) {
        int n, k; cin >> n >> k;
        vector<int> nums(n), cost(n);
        for (auto& x : nums) cin >> x;
        for (auto& x : cost) cin >> x;
        cout << Solution().minimumCost(nums, cost, k) << "\n";
    }
}
