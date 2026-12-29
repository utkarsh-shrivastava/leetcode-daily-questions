// 3530. Maximum Profit from Valid Topological Order in DAG — OPTIMAL (bitmask dynamic programming)
// https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
// Idea: we don't care in which order the nodes were placed, only WHICH nodes are placed. So one bitmask (one
//   yes/no bit per node) is the whole state, and dp[mask] = best profit after placing exactly those nodes.
//   The next position is simply (number of placed nodes) + 1.
// Time: O(2^n * n)   Space: O(2^n)
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        vector<int> need(n, 0);                             // need[v] = bits of the nodes that must come before v
        for (auto& e : edges) need[e[1]] |= 1 << e[0];

        int full = (1 << n) - 1;
        vector<int> dp(full + 1, -1);                       // dp[mask] = best profit with exactly these nodes placed
        dp[0] = 0;                                          // nothing placed yet
        for (int mask = 0; mask < full; mask++) {
            if (dp[mask] < 0) continue;                     // no valid order places exactly these nodes
            int position = __builtin_popcount(mask) + 1;    // placed nodes + 1
            for (int v = 0; v < n; v++) {
                bool isPlaced = (mask >> v) & 1;
                if (isPlaced || (need[v] & mask) != need[v]) continue;
                int next = mask | (1 << v);                 // turn on v's bit
                dp[next] = max(dp[next], dp[mask] + score[v] * position);
            }
        }
        return dp[full];
    }
};

int main() { // test harness: T cases of "n m" + score + m edges; prints the answer per case
    int t; cin >> t;
    while (t--) {
        int n, m; cin >> n >> m;
        vector<int> score(n);
        for (auto& x : score) cin >> x;
        vector<vector<int>> edges(m, vector<int>(2));
        for (auto& e : edges) cin >> e[0] >> e[1];
        cout << Solution().maxProfit(n, edges, score) << "\n";
    }
}
