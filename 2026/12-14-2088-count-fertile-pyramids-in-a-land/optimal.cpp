// 2088. Count Fertile Pyramids in a Land — OPTIMAL (dynamic programming)
// https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
// Idea: h = height of the tallest pyramid whose top is this cell.
//   Fill from the bottom row up: h = 1 + min(h of the three cells below), barren cell = 0.
//   A cell with height h is the top of h - 1 pyramids, so add h - 1.
//   Upside-down pyramids: run the same thing on the flipped grid.
// Time: O(m · n)   Space: O(n)
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
    int count(const vector<vector<int>>& g) {
        int m = g.size(), n = g[0].size(), total = 0;
        vector<int> below(n, 0);                         // heights of the row underneath
        for (int i = m - 1; i >= 0; i--) {               // bottom -> top
            vector<int> cur(n, 0);
            for (int j = 0; j < n; j++) {
                if (!g[i][j]) continue;
                cur[j] = (j > 0 && j < n - 1) ? 1 + min({below[j - 1], below[j], below[j + 1]}) : 1;
                total += cur[j] - 1;                     // each cell adds height minus one
            }
            below = cur;
        }
        return total;
    }

public:
    int countPyramids(vector<vector<int>>& grid) {
        vector<vector<int>> flipped(grid.rbegin(), grid.rend());
        return count(grid) + count(flipped);
    }
};

int main() { // test harness: reads T cases from stdin, prints one answer per line
    int t; cin >> t;
    while (t--) {
        int m, n; cin >> m >> n;
        vector<vector<int>> g(m, vector<int>(n));
        for (auto& row : g) for (auto& x : row) cin >> x;
        cout << Solution().countPyramids(g) << "\n";
    }
}
