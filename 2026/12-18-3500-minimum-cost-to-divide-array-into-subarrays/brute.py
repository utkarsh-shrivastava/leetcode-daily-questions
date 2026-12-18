# 3500. Minimum Cost to Divide Array Into Subarrays — BRUTE FORCE (try every way to cut)
# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
# Idea: between every two neighbours we either cut or we don't, so there are 2^(n-1) ways to divide the array.
#   Try every one, price each piece straight from the formula (prefix of nums up to its end, plus k times its
#   order, times the sum of its costs) and keep the cheapest total.
# Time: O(2^n * n)   Space: O(n)
import sys
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        best = None
        for mask in range(1 << (n - 1)):                  # bit j set = cut after index j
            total, order, start, prefix = 0, 1, 0, 0
            for r in range(n):
                prefix += nums[r]                         # nums[0] + ... + nums[r]
                if r == n - 1 or mask >> r & 1:           # a piece ends at r
                    total += (prefix + k * order) * sum(cost[start:r + 1])
                    order += 1
                    start = r + 1
            best = total if best is None else min(best, total)
        return best


if __name__ == "__main__":  # test harness: T cases of "n k" + nums + cost; prints the answer per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        n, k = int(data[p]), int(data[p + 1]); p += 2
        nums = [int(x) for x in data[p:p + n]]; p += n
        cost = [int(x) for x in data[p:p + n]]; p += n
        print(Solution().minimumCost(nums, cost, k))
