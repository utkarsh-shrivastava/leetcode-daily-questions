# 2104. Sum of Subarray Ranges — OPTIMAL (monotonic stack, contribution of each number)
# https://leetcode.com/problems/sum-of-subarray-ranges/
# Idea: the sum of all ranges = (sum of every subarray's largest) - (sum of every subarray's smallest).
#   Flip the question: in how many subarrays is nums[i] the largest? Find how far it reaches left and right
#   before a bigger number blocks it; that is left x right subarrays, so it adds nums[i] x left x right.
#   A monotonic stack finds those walls for every number in one pass. Do the same for the smallest and subtract.
#   Ties: a number stops at a bigger one on its left, but at a bigger-or-equal one on its right, so a subarray
#   with two equal largest numbers is counted only once.
# Time: O(n)   Space: O(n)
import sys
from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        return self.sum_of(nums, lambda a, b: a > b) - self.sum_of(nums, lambda a, b: a < b)

    def sum_of(self, nums: List[int], beats) -> int:
        """sum over all subarrays of their largest (beats = '>') or smallest (beats = '<')"""
        n = len(nums)
        total = 0
        stack = []                                # indexes, each one 'beaten' by the one below it
        for j in range(n + 1):                    # j == n is a sentinel that empties the stack
            while stack and (j == n or not beats(nums[stack[-1]], nums[j])):
                i = stack.pop()                   # nums[j] is the right wall for nums[i]
                left = i - (stack[-1] if stack else -1)   # the new top is the left wall
                right = j - i
                total += nums[i] * left * right   # nums[i] wins left x right subarrays
            stack.append(j)
        return total


if __name__ == "__main__":  # test harness: T cases of "n" + n numbers; prints one answer per line
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        n = int(data[p]); p += 1
        nums = [int(x) for x in data[p:p + n]]; p += n
        print(Solution().subArrayRanges(nums))
