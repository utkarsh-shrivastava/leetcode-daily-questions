# 278. First Bad Version — OPTIMAL (Binary Search)
# https://leetcode.com/problems/first-bad-version/
# Idea: all the good versions come first, then all the bad ones. So one check in the middle rules out half of them:
#   middle is good -> the answer is after it, middle is bad -> the answer is the middle or something before it.
# Time: O(log n)   Space: O(1)
import sys

first_bad = 1  # test stand-in: LeetCode hides this and gives you isBadVersion()


def isBadVersion(version: int) -> bool:
    return version >= first_bad


class Solution:
    def firstBadVersion(self, n: int) -> int:
        low, high = 1, n                        # the answer is always between low and high
        while low < high:
            mid = low + (high - low) // 2       # low plus half of the gap
            if isBadVersion(mid):
                high = mid                      # mid itself could be the first bad one, so keep it
            else:
                low = mid + 1                   # mid and everything before it is good
        return low                              # low and high meet at the first bad version


if __name__ == "__main__":  # test harness: T, then T lines "n bad"; prints one answer per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        n, first_bad = map(int, line.split())
        print(Solution().firstBadVersion(n))
