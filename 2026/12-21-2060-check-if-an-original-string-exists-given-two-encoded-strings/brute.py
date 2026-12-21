# 2060. Check if an Original String Exists Given Two Encoded Strings — BRUTE FORCE (every reading of both strings)
# https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
# Idea: write out every way to read s1 and every way to read s2. A number becomes that many blanks ('?'), a letter
#   stays a letter. Then compare every pair: same length, and wherever both have a letter, the letters match.
# Time: O(R1 * R2 * L), where R = readings of a string (a 3-digit group has 4, so up to 4^10, about a million)
#   and L = the length of a reading.   Space: O((R1 + R2) * L)
import sys
from typing import List


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        first, second = self.readings(s1), self.readings(s2)
        return any(self.match(a, b) for a in first for b in second)   # compare every pair

    def readings(self, s: str) -> List[str]:
        """every way to read s, with '?' for each hidden letter"""
        if not s:
            return [""]
        if s[0].isalpha():
            return [s[0] + rest for rest in self.readings(s[1:])]
        out = []
        k = 0
        while k < len(s) and s[k].isdigit():      # read 1 digit, 2 digits, 3 digits...
            k += 1
            blanks = "?" * int(s[:k])
            out += [blanks + rest for rest in self.readings(s[k:])]
        return out

    def match(self, a: str, b: str) -> bool:
        return len(a) == len(b) and all(x == y or x == "?" or y == "?" for x, y in zip(a, b))


if __name__ == "__main__":  # test harness: T, then T lines of "s1 s2"; prints true/false per line
    data = sys.stdin.read().split()
    for t in range(int(data[0])):
        print("true" if Solution().possiblyEquals(data[1 + 2 * t], data[2 + 2 * t]) else "false")
