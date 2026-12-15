# 2088. Count Fertile Pyramids in a Land — OPTIMAL (dynamic programming)
# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
# Idea: h = height of the tallest pyramid whose top is this cell.
#   Fill from the bottom row up: h = 1 + min(h of the three cells below), barren cell = 0.
#   A cell with height h is the top of h - 1 pyramids (heights 2..h), so add h - 1.
#   Upside-down pyramids: run the same thing on the flipped grid.
# Time: O(m · n)   Space: O(n)
import sys
from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            n, total = len(g[0]), 0
            below = [0] * n                                  # heights of the row underneath
            for row in reversed(g):                          # bottom -> top
                cur = [0] * n
                for j, cell in enumerate(row):
                    if cell:
                        cur[j] = 1 + min(below[j - 1], below[j], below[j + 1]) if 0 < j < n - 1 else 1
                        total += cur[j] - 1                  # each cell adds height minus one
                below = cur
            return total

        return count(grid) + count(grid[::-1])


if __name__ == "__main__":  # test harness input: T, then for each case "m n" and m rows
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        m, n = int(data[p]), int(data[p + 1]); p += 2
        g = [[int(data[p + i * n + j]) for j in range(n)] for i in range(m)]; p += m * n
        print(Solution().countPyramids(g))
