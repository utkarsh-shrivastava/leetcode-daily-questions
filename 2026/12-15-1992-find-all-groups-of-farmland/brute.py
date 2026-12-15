# 1992. Find All Groups of Farmland — BRUTE FORCE (flood fill, like counting islands)
# https://leetcode.com/problems/find-all-groups-of-farmland/
# Idea: from every unvisited farmland cell, explore the whole group with depth-first search
#   and keep the smallest and largest row and column seen: those are the two corners.
#   It visits every cell and needs a visited grid. (Written with an explicit stack: recursive DFS on a
#   300 x 300 farm can go ~90,000 calls deep and crash.)
# Time: O(m · n)   Space: O(m · n) for the visited grid and the stack
import sys
from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        seen = [[False] * n for _ in range(m)]
        groups = []
        for r in range(m):
            for c in range(n):
                if land[r][c] == 1 and not seen[r][c]:
                    r1, c1, r2, c2 = r, c, r, c
                    stack = [(r, c)]
                    seen[r][c] = True
                    while stack:                                  # crawl through the whole group
                        i, j = stack.pop()
                        r1, c1, r2, c2 = min(r1, i), min(c1, j), max(r2, i), max(c2, j)
                        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                            if 0 <= a < m and 0 <= b < n and land[a][b] == 1 and not seen[a][b]:
                                seen[a][b] = True
                                stack.append((a, b))
                    groups.append([r1, c1, r2, c2])
        return groups


if __name__ == "__main__":  # test harness: T cases of "m n" + rows; prints "k r1 c1 r2 c2 ..." per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        m, n = int(data[p]), int(data[p + 1]); p += 2
        g = [[int(data[p + i * n + j]) for j in range(n)] for i in range(m)]; p += m * n
        res = Solution().findFarmland(g)
        print(len(res), *[x for grp in res for x in grp])
