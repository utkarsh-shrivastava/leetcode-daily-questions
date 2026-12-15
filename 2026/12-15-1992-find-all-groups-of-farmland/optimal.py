# 1992. Find All Groups of Farmland — OPTIMAL (smart matrix scan: find the corners)
# https://leetcode.com/problems/find-all-groups-of-farmland/
# Idea: every group is a rectangle, so it is fully described by two corners.
#   Scan row by row. A cell is a TOP-LEFT corner if it is farmland and the cell above and the cell to its left
#   are not. From there, walk right until the farmland ends and walk down until it ends: that is the bottom-right.
#   Every other cell of a group has farmland above or to its left, so it is skipped with no visited grid.
# Time: O(m · n)   Space: O(1) extra (besides the answer)
import sys
from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        groups = []
        for r in range(m):
            for c in range(n):
                if land[r][c] == 0:
                    continue
                if (r > 0 and land[r - 1][c] == 1) or (c > 0 and land[r][c - 1] == 1):
                    continue                                      # not a top-left corner: skip
                r2, c2 = r, c
                while c2 + 1 < n and land[r][c2 + 1] == 1:        # walk right
                    c2 += 1
                while r2 + 1 < m and land[r2 + 1][c] == 1:        # walk down
                    r2 += 1
                groups.append([r, c, r2, c2])
        return groups


if __name__ == "__main__":  # test harness: T cases of "m n" + rows; prints "k r1 c1 r2 c2 ..." per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        m, n = int(data[p]), int(data[p + 1]); p += 2
        g = [[int(data[p + i * n + j]) for j in range(n)] for i in range(m)]; p += m * n
        res = Solution().findFarmland(g)
        print(len(res), *[x for grp in res for x in grp])
