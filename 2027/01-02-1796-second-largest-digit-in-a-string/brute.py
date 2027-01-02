# 1796. Second Largest Digit in a String — BRUTE FORCE (sort every digit)
# https://leetcode.com/problems/second-largest-digit-in-a-string/
# Idea: pull out every digit, sort them from biggest to smallest, then walk down until the value changes.
#   The first value that isn't the biggest is the answer. If it never changes, return -1.
# Time: O(n log n) (sorting up to n digits)   Space: O(n)
import sys


class Solution:
    def secondHighest(self, s: str) -> int:
        digits = [int(c) for c in s if c.isdigit()]  # pull out every digit
        digits.sort(reverse=True)                    # biggest to smallest
        for d in digits:                             # walk down until the value changes
            if d != digits[0]:
                return d                             # first value below the biggest
        return -1                                    # no digits, or only one distinct digit


if __name__ == "__main__":  # test harness: T, then T strings (one per line); prints one answer per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        print(Solution().secondHighest(line))
