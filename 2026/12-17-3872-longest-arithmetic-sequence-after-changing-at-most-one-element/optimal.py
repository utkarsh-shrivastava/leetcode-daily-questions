# 3872. Longest Arithmetic Sequence After Changing At Most One Element — OPTIMAL (prefix & suffix arrays)
# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# Idea: left[i] = length of the arithmetic stretch that ENDS at i, right[i] = the stretch that STARTS at i.
#   Replacing nums[i] always extends one side by one. And if the gap between its two neighbours is even, half the gap
#   is the step: the new number joins both neighbours, plus the whole stretch on each side that has that same step.
# Time: O(n)   Space: O(n)
import sys
from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        left, right = [2] * n, [2] * n                    # any two numbers are arithmetic
        left[0] = right[n - 1] = 1
        for i in range(2, n):                             # stretch ending at i
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
        for i in range(n - 3, -1, -1):                    # stretch starting at i
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
        best = 0
        for i in range(n):                                # replace nums[i]
            if i > 0:
                best = max(best, left[i - 1] + 1)         # extend the stretch on the left
            if i < n - 1:
                best = max(best, right[i + 1] + 1)        # extend the stretch on the right
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                step = (nums[i + 1] - nums[i - 1]) // 2   # the gap splits into two equal steps
                total = 3                                 # left neighbour + new number + right neighbour
                if i >= 2 and nums[i - 1] - nums[i - 2] == step:
                    total += left[i - 1] - 1              # the left stretch has the same step: join it
                if i + 2 < n and nums[i + 2] - nums[i + 1] == step:
                    total += right[i + 1] - 1             # the right stretch has the same step: join it
                best = max(best, total)
        return best                                       # (replacing a number never hurts, so this covers "no change")


if __name__ == "__main__":  # test harness: T cases of "n" + n numbers; prints the answer per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        n = int(data[p]); p += 1
        nums = [int(x) for x in data[p:p + n]]; p += n
        print(Solution().longestArithmetic(nums))
