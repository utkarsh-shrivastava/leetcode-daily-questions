# 3530. Maximum Profit from Valid Topological Order in DAG — BRUTE FORCE (try every valid order)
# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
# Idea: build the order one node at a time. At every step, try every node whose arrows are all satisfied,
#   give it the next position (score * position), and go on until all nodes are placed. Keep the best total.
# Time: O(n! * n) in the worst case (no edges)   Space: O(n)
import sys
from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        before = [[] for _ in range(n)]                   # before[v] = nodes that must come before v
        for u, v in edges:
            before[v].append(u)
        placed = [False] * n

        def go(position: int) -> int:                     # best profit from this position to the end
            if position > n:
                return 0
            best = 0
            for v in range(n):                            # try every node that is allowed next
                if not placed[v] and all(placed[u] for u in before[v]):
                    placed[v] = True
                    best = max(best, score[v] * position + go(position + 1))
                    placed[v] = False                     # undo, and try the next one
            return best

        return go(1)


if __name__ == "__main__":  # test harness: T cases of "n m" + score + m edges; prints the answer per case
    data = [int(x) for x in sys.stdin.read().split()]; p = 1
    for _ in range(data[0]):
        n, m = data[p], data[p + 1]; p += 2
        score = data[p:p + n]; p += n
        edges = [[data[p + 2 * i], data[p + 2 * i + 1]] for i in range(m)]; p += 2 * m
        print(Solution().maxProfit(n, edges, score))
