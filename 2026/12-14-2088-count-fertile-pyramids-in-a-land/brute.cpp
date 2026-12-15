// 2088. Count Fertile Pyramids in a Land — BRUTE FORCE
// https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
// Idea: try every cell as the top, grow the pyramid row by row, and check every cell inside it.
// Time: O(m · n · min(m, n)^2)   Space: O(1)
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
    int count(const vector<vector<int>>& g) {
        int m = g.size(), n = g[0].size(), total = 0;
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++)
                for (int h = 2; r + h - 1 < m && c - (h - 1) >= 0 && c + (h - 1) < n; h++) {
                    bool ok = true;                      // check every cell of the pyramid of height h
                    for (int k = r; k < r + h && ok; k++)
                        for (int j = c - (k - r); j <= c + (k - r) && ok; j++) ok = g[k][j] == 1;
                    if (!ok) break;                      // a barren cell inside: taller ones fail too
                    total++;
                }
        return total;
    }

public:
    int countPyramids(vector<vector<int>>& grid) {
        vector<vector<int>> flipped(grid.rbegin(), grid.rend());
        return count(grid) + count(flipped);             // upside-down = same count on the flipped grid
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
