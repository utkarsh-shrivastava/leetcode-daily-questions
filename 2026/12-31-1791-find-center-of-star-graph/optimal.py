# 1791. Find Center of Star Graph — OPTIMAL (Node Degree: compare two edges)
# https://leetcode.com/problems/find-center-of-star-graph/
# Idea: an outer node has a degree of one, so it shows up in one edge and never again. Every edge touches the center,
#   so the first two edges share exactly one node, and that node is the center.
# Time: O(1)   Space: O(1)
import sys
from typing import List


class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        u, v = edges[0]                         # the center is one of these two
        if u in edges[1]:                       # u shows up twice -> its degree is at least two
            return u
        return v                                # u is an outer node, so it must be v


if __name__ == "__main__":  # test harness: T, then T lines "u1 v1 u2 v2 ..."; prints one answer per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        a = list(map(int, line.split()))
        print(Solution().findCenter([a[i:i + 2] for i in range(0, len(a), 2)]))
