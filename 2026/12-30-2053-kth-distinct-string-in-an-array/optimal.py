# 2053. Kth Distinct String in an Array — OPTIMAL (Hash Map)
# https://leetcode.com/problems/kth-distinct-string-in-an-array/
# Idea: pass 1 counts every string in a hash map. Pass 2 walks the list again, in the original order: every string
#   with a count of one takes one off k, and when k hits zero, that string is the answer.
# Time: O(n) (two passes; strings are at most 5 letters, so hashing one is O(1))   Space: O(n)
import sys
from typing import List


class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        count = {}
        for s in arr:                           # pass 1: count every string
            count[s] = count.get(s, 0) + 1
        for s in arr:                           # pass 2: same list, original order
            if count[s] == 1:                   # distinct -> take one off k
                k -= 1
                if k == 0:
                    return s                    # k hit zero -> that's the answer
        return ""                               # fewer than k distinct strings


if __name__ == "__main__":  # test harness: T, then T lines "k s1 .. sn"; prints one answer per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        k, *arr = line.split()
        print(Solution().kthDistinct(arr, int(k)))
