# 1961. Check If String Is a Prefix of Array — BRUTE FORCE (build every prefix string)
# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
# Idea: there are only n prefix strings: words[0], words[0]+words[1], and so on.
#   Build each one from scratch by gluing the first k words together, and check if it equals s.
# Time: O(n * L) where L is the total length of the words (each prefix is rebuilt)   Space: O(L)
import sys
from typing import List


class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        for k in range(1, len(words) + 1):
            prefix = ""
            for w in words[:k]:                   # glue the first k words together again
                prefix += w
            if prefix == s:                       # one of the prefix strings is exactly s
                return True
        return False


if __name__ == "__main__":  # test harness: T cases of "s n" + n words; prints true/false per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        s, n = data[p], int(data[p + 1]); p += 2
        words = data[p:p + n]; p += n
        print("true" if Solution().isPrefixString(s, words) else "false")
