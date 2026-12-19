# 1961. Check If String Is a Prefix of Array — OPTIMAL (two pointers)
# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
# Idea: one pointer walks along s, the other walks through the words. Every letter of the next word must match
#   the letter under the s pointer. If s runs out in the middle of a word, or a letter differs, the answer is false.
#   If s runs out exactly at the end of a word, the answer is true.
# Time: O(len(s)) (we stop as soon as s is used up)   Space: O(1)
import sys
from typing import List


class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        i = 0                                     # pointer into s
        for w in words:                           # pointer through the words
            for ch in w:
                if i == len(s) or s[i] != ch:     # s ran out mid-word, or a letter differs
                    return False
                i += 1
            if i == len(s):                       # s ended exactly at a word boundary
                return True
        return False                              # used every word and s still has letters left


if __name__ == "__main__":  # test harness: T cases of "s n" + n words; prints true/false per case
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        s, n = data[p], int(data[p + 1]); p += 2
        words = data[p:p + n]; p += n
        print("true" if Solution().isPrefixString(s, words) else "false")
