# 2088. Count Fertile Pyramids in a Land — BRUTE FORCE
# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
# Idea: try every cell as the top, grow the pyramid row by row, and check every cell inside it.
# Time: O(m · n · min(m, n)^2)   Space: O(1)
import sys
from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            m, n, total = len(g), len(g[0]), 0
            for r in range(m):
                for c in range(n):
                    h = 2                                   # a pyramid needs at least two rows
                    while r + h - 1 < m and c - (h - 1) >= 0 and c + (h - 1) < n:
                        # check every cell of the pyramid of height h with its top at (r, c)
                        if not all(g[k][j] for k in range(r, r + h) for j in range(c - (k - r), c + (k - r) + 1)):
                            break                           # a barren cell inside: taller ones fail too
                        total += 1
                        h += 1
            return total

        return count(grid) + count(grid[::-1])              # upside-down = normal pyramids on the flipped grid


if __name__ == "__main__":  # test harness input: T, then for each case "m n" and m rows
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        m, n = int(data[p]), int(data[p + 1]); p += 2
        g = [[int(data[p + i * n + j]) for j in range(n)] for i in range(m)]; p += m * n
        print(Solution().countPyramids(g))
