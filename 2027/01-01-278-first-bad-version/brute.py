# 278. First Bad Version — BRUTE FORCE (check every version in order)
# https://leetcode.com/problems/first-bad-version/
# Idea: start at version 1 and check them one by one. The first one that is bad is the answer.
# Time: O(n)   Space: O(1)
import sys

first_bad = 1  # test stand-in: LeetCode hides this and gives you isBadVersion()


def isBadVersion(version: int) -> bool:
    return version >= first_bad


class Solution:
    def firstBadVersion(self, n: int) -> int:
        for version in range(1, n):             # one by one, from the start
            if isBadVersion(version):           # the first bad one we meet
                return version
        return n                                # all the others are good, so it's the last one


if __name__ == "__main__":  # test harness: T, then T lines "n bad"; prints one answer per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        n, first_bad = map(int, line.split())
        print(Solution().firstBadVersion(n))
