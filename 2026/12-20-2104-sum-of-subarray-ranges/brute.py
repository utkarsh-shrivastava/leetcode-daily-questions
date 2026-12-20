# 2104. Sum of Subarray Ranges — BRUTE FORCE (every subarray)
# https://leetcode.com/problems/sum-of-subarray-ranges/
# Idea: try every subarray. Fix a start, stretch the end one step at a time, and keep the running largest and
#   smallest number. Each subarray adds largest minus smallest to the total.
# Time: O(n^2)   Space: O(1)
import sys
from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        total = 0
        for i in range(len(nums)):                # every start
            big = small = nums[i]
            for j in range(i, len(nums)):         # stretch the end
                big = max(big, nums[j])
                small = min(small, nums[j])
                total += big - small              # this subarray's range
        return total


if __name__ == "__main__":  # test harness: T cases of "n" + n numbers; prints one answer per line
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        n = int(data[p]); p += 1
        nums = [int(x) for x in data[p:p + n]]; p += n
        print(Solution().subArrayRanges(nums))
