# 3530. Maximum Profit from Valid Topological Order in DAG — OPTIMAL (bitmask dynamic programming)
# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
# Idea: we don't care in which order the nodes were placed, only WHICH nodes are placed. So one bitmask (one
#   yes/no bit per node) is the whole state, and dp[mask] = best profit after placing exactly those nodes.
#   The next position is simply (number of placed nodes) + 1.
# Time: O(2^n * n)   Space: O(2^n)
# Python only: a small shortcut keeps it fast. If two allowed nodes point to exactly the same nodes, the smaller
#   score should always go first (swapping them can only help), so we only try the smallest one of each such group.
import sys
from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        need = [0] * n                                    # need[v] = bits of the nodes that must come before v
        after = [0] * n                                   # after[u] = bits of the nodes u points to
        for u, v in edges:
            need[v] |= 1 << u
            after[u] |= 1 << v
        by_score = sorted(range(n), key=lambda v: score[v])

        full = (1 << n) - 1
        dp = [-1] * (full + 1)                            # dp[mask] = best profit with exactly these nodes placed
        dp[0] = 0                                         # nothing placed yet
        for mask in range(full):
            if dp[mask] < 0:                              # no valid order places exactly these nodes
                continue
            position = bin(mask).count("1") + 1           # placed nodes + 1
            tried = set()                                 # the Python shortcut: one node per group
            for v in by_score:
                allowed = not mask >> v & 1 and need[v] & mask == need[v]
                if allowed and after[v] not in tried:
                    tried.add(after[v])
                    new = mask | 1 << v                   # turn on v's bit
                    dp[new] = max(dp[new], dp[mask] + score[v] * position)
        return dp[full]


if __name__ == "__main__":  # test harness: T cases of "n m" + score + m edges; prints the answer per case
    data = [int(x) for x in sys.stdin.read().split()]; p = 1
    for _ in range(data[0]):
        n, m = data[p], data[p + 1]; p += 2
        score = data[p:p + n]; p += n
        edges = [[data[p + 2 * i], data[p + 2 * i + 1]] for i in range(m)]; p += 2 * m
        print(Solution().maxProfit(n, edges, score))
