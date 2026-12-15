// 1992. Find All Groups of Farmland — OPTIMAL (smart matrix scan: find the corners)
// https://leetcode.com/problems/find-all-groups-of-farmland/
// Idea: every group is a rectangle, so it is fully described by two corners.
//   Scan row by row. A cell is a TOP-LEFT corner if it is farmland and the cell above and the cell to its left
//   are not. From there, walk right and walk down until the farmland ends: that is the bottom-right.
//   Every other cell of a group has farmland above or to its left, so it is skipped with no visited grid.
// Time: O(m · n)   Space: O(1) extra (besides the answer)
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        int m = land.size(), n = land[0].size();
        vector<vector<int>> groups;
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) {
                if (!land[r][c]) continue;
                if ((r > 0 && land[r - 1][c]) || (c > 0 && land[r][c - 1])) continue; // not a top-left corner
                int r2 = r, c2 = c;
                while (c2 + 1 < n && land[r][c2 + 1]) c2++;    // walk right
                while (r2 + 1 < m && land[r2 + 1][c]) r2++;    // walk down
                groups.push_back({r, c, r2, c2});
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
