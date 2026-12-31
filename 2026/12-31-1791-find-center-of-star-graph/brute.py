# 1791. Find Center of Star Graph — BRUTE FORCE (count every node's edges from scratch)
# https://leetcode.com/problems/find-center-of-star-graph/
# Idea: take every node, scan the whole edge list, and count how many edges it is in.
#   The node that is in all n - 1 edges is the center.
# Time: O(n^2)   Space: O(1)
import sys
from typing import List


class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        n = len(edges) + 1
        for node in range(1, n + 1):            # try every node
            count = 0
            for u, v in edges:                  # scan the whole list for it
                if node == u or node == v:
                    count += 1
            if count == n - 1:                  # in every edge -> it's the center
                return node
        return -1                               # never happens: the input is always a star


if __name__ == "__main__":  # test harness: T, then T lines "u1 v1 u2 v2 ..."; prints one answer per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        a = list(map(int, line.split()))
        print(Solution().findCenter([a[i:i + 2] for i in range(0, len(a), 2)]))
