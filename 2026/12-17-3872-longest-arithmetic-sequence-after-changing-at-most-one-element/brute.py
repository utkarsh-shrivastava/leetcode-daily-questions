# 3872. Longest Arithmetic Sequence After Changing At Most One Element — BRUTE FORCE (try every replacement)
# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# Idea: try replacing every element in turn. Only three new values are worth trying: continue the step of the two
#   numbers before it, continue the step of the two numbers after it, or sit exactly halfway between its neighbours.
#   After each try, scan the whole array for the longest arithmetic stretch (same step all the way).
#   About 3n tries, and each try scans n elements: n times n steps.
# Time: O(n^2)   Space: O(n) for the copy
import sys
from typing import List


def longest_stretch(a: List[int]) -> int:
    best = cur = min(len(a), 2)                           # any two numbers are arithmetic
    for i in range(2, len(a)):
        cur = cur + 1 if a[i] - a[i - 1] == a[i - 1] - a[i - 2] else 2
        best = max(best, cur)
    return best


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        best = longest_stretch(nums)                      # no replacement at all
        for i in range(n):                                # try replacing nums[i]
            values = []
            if i >= 2:                                    # continue the step from the left
                values.append(2 * nums[i - 1] - nums[i - 2])
            if i + 2 < n:                                 # continue the step from the right
                values.append(2 * nums[i + 1] - nums[i + 2])
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                values.append((nums[i - 1] + nums[i + 1]) // 2)   # halfway between the neighbours
            for v in values:
                a = nums[:]
                a[i] = v
                best = max(best, longest_stretch(a))      # scan the whole array again
        return best


if __name__ == "__main__":  # test harness: T cases of "n" + n numbers; prints the answer per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        n = int(data[p]); p += 1
        nums = [int(x) for x in data[p:p + n]]; p += n
        print(Solution().longestArithmetic(nums))
