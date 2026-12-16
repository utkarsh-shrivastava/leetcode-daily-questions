# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element — OPTIMAL (prefix & suffix arrays)
# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
# Idea: left[i] = length of the non-decreasing run that ENDS at i, right[i] = the run that STARTS at i.
#   Replacing nums[i] can glue the run ending at i-1 to the run starting at i+1, if nums[i-1] <= nums[i+1]:
#   that gives left[i-1] + 1 + right[i+1]. If they can't be glued, it still extends one side by one.
# Time: O(n)   Space: O(n)
import sys
from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = [1] * n, [1] * n
        for i in range(1, n):                             # run ending at i
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):                    # run starting at i
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
        best = max(left)                                  # no replacement
        for i in range(n):                                # replace nums[i]
            if i > 0:
                best = max(best, left[i - 1] + 1)         # extend the run on the left
            if i < n - 1:
                best = max(best, right[i + 1] + 1)        # extend the run on the right
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                best = max(best, left[i - 1] + 1 + right[i + 1])   # glue both runs together
        return best


if __name__ == "__main__":  # test harness: T cases of "n" + n numbers; prints the answer per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        n = int(data[p]); p += 1
        nums = [int(x) for x in data[p:p + n]]; p += n
        print(Solution().longestSubarray(nums))
