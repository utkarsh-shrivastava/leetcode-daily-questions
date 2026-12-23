# 2262. Total Appeal of A String — OPTIMAL (Dynamic Programming: substrings ending here + last seen position)
# https://leetcode.com/problems/total-appeal-of-a-string/
# Idea: let cur = total appeal of all substrings that END at the current letter. Moving one letter right,
#   every old substring is extended by this letter, plus the new one-letter substring. The new letter only
#   adds 1 to the substrings that didn't contain it yet: those that start after its last position.
#   So cur = cur + (i - last[c]), and the answer is the sum of cur over every i.
# Time: O(n)   Space: O(1)  (26 last positions)
import sys


class Solution:
    def appealSum(self, s: str) -> int:
        last = {}               # last position of each letter (-1 if never seen)
        cur = 0                 # total appeal of the substrings ending at i
        total = 0
        for i, c in enumerate(s):
            gain = i - last.get(c, -1)      # substrings ending here that see c for the first time
            cur += gain                     # cur grows by the gain
            total += cur                    # add every substring ending at i
            last[c] = i
        return total


if __name__ == "__main__":  # test harness: T cases, one string per line; prints one answer per line
    data = sys.stdin.read().split()
    for k in range(int(data[0])):
        print(Solution().appealSum(data[1 + k]))
