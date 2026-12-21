# 2060. Check if an Original String Exists Given Two Encoded Strings — OPTIMAL (dynamic programming on the gap)
# https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
# Idea: keep a pointer on each string and one number, the gap: how many hidden letters (blanks) s1 is ahead of s2.
#   Negative means s2 is ahead. Whoever is behind moves next: a letter fills one blank, a number (1, 2 or 3 digits)
#   jumps that far. When the gap is zero, a number may move ahead, but two letters must match.
#   Both strings finished with gap zero = true.
#   Remember every (i, j, gap) already tried, so no spot is solved twice.
# A group has at most 3 digits, so the gap always stays between -999 and 999.
# Time: O(n * m * 1000)   Space: O(n * m * 1000)
import sys
from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)                          # remember every spot: two pointers + the gap
        def solve(i: int, j: int, gap: int) -> bool:
            if i == n and j == m:
                return gap == 0                   # both finished and level

            if gap <= 0 and i < n and s1[i].isdigit():   # s1 is not ahead: read a number, try 1, 2 or 3 digits
                num, k = 0, i
                while k < n and s1[k].isdigit():
                    num = num * 10 + int(s1[k]); k += 1
                    if solve(k, j, gap + num):
                        return True
                return False

            if gap >= 0 and j < m and s2[j].isdigit():   # s2 is not ahead: read a number, try 1, 2 or 3 digits
                num, k = 0, j
                while k < m and s2[k].isdigit():
                    num = num * 10 + int(s2[k]); k += 1
                    if solve(i, k, gap - num):
                        return True
                return False

            if gap > 0:                           # s1 is ahead: s2's letter fills a blank
                return j < m and solve(i, j + 1, gap - 1)
            if gap < 0:                           # s2 is ahead: s1's letter fills a blank
                return i < n and solve(i + 1, j, gap + 1)
            # level: nothing is hidden, so the two letters must match
            return i < n and j < m and s1[i] == s2[j] and solve(i + 1, j + 1, 0)

        return solve(0, 0, 0)


if __name__ == "__main__":  # test harness: T, then T lines of "s1 s2"; prints true/false per line
    data = sys.stdin.read().split()
    for t in range(int(data[0])):
        print("true" if Solution().possiblyEquals(data[1 + 2 * t], data[2 + 2 * t]) else "false")
