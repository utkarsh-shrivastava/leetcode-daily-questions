// 1992. Find All Groups of Farmland — BRUTE FORCE (flood fill, like counting islands)
// https://leetcode.com/problems/find-all-groups-of-farmland/
// Idea: from every unvisited farmland cell, explore the whole group with depth-first search
//   and keep the smallest and largest row and column seen: those are the two corners.
//   It visits every cell and needs a visited grid. (Explicit stack: recursive DFS on a 300 x 300 farm
//   can go ~90,000 calls deep.)
// Time: O(m · n)   Space: O(m · n)
#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;

class Solution {
public:
    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        int m = land.size(), n = land[0].size();
        vector<vector<bool>> seen(m, vector<bool>(n, false));
        vector<vector<int>> groups;
        int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) {
                if (land[r][c] != 1 || seen[r][c]) continue;
                int r1 = r, c1 = c, r2 = r, c2 = c;
                vector<pair<int, int>> stack = {{r, c}};
                seen[r][c] = true;
                while (!stack.empty()) {                 // crawl through the whole group
                    auto [i, j] = stack.back();
                    stack.pop_back();
                    r1 = min(r1, i); c1 = min(c1, j); r2 = max(r2, i); c2 = max(c2, j);
                    for (int d = 0; d < 4; d++) {
                        int a = i + dr[d], b = j + dc[d];
                        if (a >= 0 && a < m && b >= 0 && b < n && land[a][b] == 1 && !seen[a][b]) {
                            seen[a][b] = true;
                            stack.push_back({a, b});
                        }
                    }
                }
                groups.push_back({r1, c1, r2, c2});
            }
        return groups;
    }
};

int main() { // test harness: T cases of "m n" + rows; prints "k r1 c1 r2 c2 ..." per case
    int t; cin >> t;
    while (t--) {
        int m, n; cin >> m >> n;
        vector<vector<int>> g(m, vector<int>(n));
        for (auto& row : g) for (auto& x : row) cin >> x;
        auto res = Solution().findFarmland(g);
        cout << res.size();
        for (auto& grp : res) for (int x : grp) cout << ' ' << x;
        cout << "\n";
    }
}
