# 2262. Total Appeal of A String — BRUTE FORCE (every substring, grow a set of letters)
# https://leetcode.com/problems/total-appeal-of-a-string/
# Idea: pick every start, then extend the substring one letter at a time, keeping a set of the letters seen.
#   The appeal of each substring is the size of that set, so add it to the total.
# Time: O(n^2)   Space: O(1)  (the set holds at most 26 letters)
import sys


class Solution:
    def appealSum(self, s: str) -> int:
        total = 0
        n = len(s)
        for i in range(n):                  # every start
            seen = set()
            for j in range(i, n):           # extend the substring s[i..j]
                seen.add(s[j])
                total += len(seen)          # appeal = number of distinct letters
        return total


if __name__ == "__main__":  # test harness: T cases, one string per line; prints one answer per line
    data = sys.stdin.read().split()
    for k in range(int(data[0])):
        print(Solution().appealSum(data[1 + k]))
