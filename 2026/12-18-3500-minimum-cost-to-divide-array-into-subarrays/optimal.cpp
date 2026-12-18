// 3500. Minimum Cost to Divide Array Into Subarrays — OPTIMAL (dynamic programming on suffixes)
// https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
// Idea: the "k times the order" part is the trick. Every new cut adds k times all the cost to its right,
//   so a piece starting at i pays k * (cost from i to the end) and no longer needs to know its order.
//   Now dp[i] = cheapest way to divide the suffix starting at i:
//   dp[i] = min over the piece's end j of  prefixNums[j] * cost(i..j) + k * cost(i..end) + dp[j+1].
// Time: O(n^2)   Space: O(n)
#include <algorithm>
#include <climits>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int n = nums.size();
        vector<long long> pn(n + 1, 0), pc(n + 1, 0);       // prefix sums of nums and cost
        for (int i = 0; i < n; i++) {
            pn[i + 1] = pn[i] + nums[i];
            pc[i + 1] = pc[i] + cost[i];
        }
        vector<long long> dp(n + 1, 0);                     // dp[n] = 0: nothing left to divide
        for (int i = n - 1; i >= 0; i--) {                  // the next piece starts at i
            long long extra = 1LL * k * (pc[n] - pc[i]);    // k times every cost from i to the end
            long long best = LLONG_MAX;
            for (int j = i; j < n; j++)                     // ... and ends at j
                best = min(best, pn[j + 1] * (pc[j + 1] - pc[i]) + extra + dp[j + 1]);
            dp[i] = best;
        }
        return dp[0];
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
