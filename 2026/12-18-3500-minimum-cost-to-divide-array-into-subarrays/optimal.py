# 3500. Minimum Cost to Divide Array Into Subarrays — OPTIMAL (dynamic programming on suffixes)
# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
# Idea: the "k times the order" part is the trick. Every new cut adds k times all the cost to its right,
#   so a piece starting at i pays k * (cost from i to the end) and no longer needs to know its order.
#   Now dp[i] = cheapest way to divide the suffix starting at i:
#   dp[i] = min over the piece's end j of  prefixNums[j] * cost(i..j) + k * cost(i..end) + dp[j+1].
# Time: O(n^2)   Space: O(n)
import sys
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pn = [0] * (n + 1)                                # pn[j] = nums[0] + ... + nums[j-1]
        pc = [0] * (n + 1)                                # pc[j] = cost[0] + ... + cost[j-1]
        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]
        dp = [0] * (n + 1)                                # dp[n] = 0: nothing left to divide
        for i in range(n - 1, -1, -1):                    # the next piece starts at i
            extra = k * (pc[n] - pc[i])                   # k times every cost from i to the end
            best = None
            for j in range(i, n):                         # ... and ends at j
                c = pn[j + 1] * (pc[j + 1] - pc[i]) + extra + dp[j + 1]
                best = c if best is None else min(best, c)
            dp[i] = best
        return dp[0]


if __name__ == "__main__":  # test harness: T cases of "n k" + nums + cost; prints the answer per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        n, k = int(data[p]), int(data[p + 1]); p += 2
        nums = [int(x) for x in data[p:p + n]]; p += n
        cost = [int(x) for x in data[p:p + n]]; p += n
        print(Solution().minimumCost(nums, cost, k))
