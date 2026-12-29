// 3530. Maximum Profit from Valid Topological Order in DAG — BRUTE FORCE (try every valid order)
// https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
// Idea: build the order one node at a time. At every step, try every node whose arrows are all satisfied,
//   give it the next position (score * position), and go on until all nodes are placed. Keep the best total.
// Time: O(n! * n) in the worst case (no edges)   Space: O(n)
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
    vector<vector<int>> before;                             // before[v] = nodes that must come before v
    vector<bool> placed;

    bool allowed(int v) {
        for (int u : before[v]) if (!placed[u]) return false;
        return true;
    }

    int go(int position, vector<int>& score) {              // best profit from this position to the end
        int n = score.size(), best = 0;
        if (position > n) return 0;
        for (int v = 0; v < n; v++) {                       // try every node that is allowed next
            if (placed[v] || !allowed(v)) continue;
            placed[v] = true;
            best = max(best, score[v] * position + go(position + 1, score));
            placed[v] = false;                              // undo, and try the next one
        }
        return best;
    }

public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        before.assign(n, {});
        placed.assign(n, false);
        for (auto& e : edges) before[e[1]].push_back(e[0]);
        return go(1, score);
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
