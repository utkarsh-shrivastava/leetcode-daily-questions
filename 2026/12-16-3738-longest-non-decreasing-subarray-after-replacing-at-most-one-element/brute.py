# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element — BRUTE FORCE (try every replacement)
# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
# Idea: try replacing every element in turn. The best new value is always one of its neighbours
#   (copy the left one to join the run on the left, or the right one to join the run on the right).
#   After each try, scan the whole array for the longest non-decreasing run.
#   n tries, and each try scans n elements: n times n steps.
# Time: O(n^2)   Space: O(n) for the copy
import sys
from typing import List


def longest_run(a: List[int]) -> int:
    best = cur = 1
    for i in range(1, len(a)):
        cur = cur + 1 if a[i] >= a[i - 1] else 1
        best = max(best, cur)
    return best


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        best = longest_run(nums)                          # no replacement at all
        for i in range(n):                                # try replacing nums[i]
            for j in (i - 1, i + 1):                      # ...with a neighbour's value
                if 0 <= j < n:
                    a = nums[:]
                    a[i] = nums[j]
                    best = max(best, longest_run(a))      # scan the whole array again
        return best


if __name__ == "__main__":  # test harness: T cases of "n" + n numbers; prints the answer per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        n = int(data[p]); p += 1
        nums = [int(x) for x in data[p:p + n]]; p += n
        print(Solution().longestSubarray(nums))
