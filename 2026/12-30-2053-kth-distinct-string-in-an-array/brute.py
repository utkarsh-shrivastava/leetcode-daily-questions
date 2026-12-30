# 2053. Kth Distinct String in an Array — BRUTE FORCE (count every string from scratch)
# https://leetcode.com/problems/kth-distinct-string-in-an-array/
# Idea: go through the list, and for each string scan the whole list again to count how many times it shows up.
#   A count of one means it's distinct. The k-th distinct one is the answer.
# Time: O(n^2) string comparisons   Space: O(1)
import sys
from typing import List


class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        for s in arr:                           # every string, in order
            count = 0
            for other in arr:                   # scan the whole list for it
                if other == s:
                    count += 1
            if count == 1:                      # shows up only once -> distinct
                k -= 1
                if k == 0:
                    return s                    # the k-th distinct one
        return ""                               # fewer than k distinct strings


if __name__ == "__main__":  # test harness: T, then T lines "k s1 .. sn"; prints one answer per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        k, *arr = line.split()
        print(Solution().kthDistinct(arr, int(k)))
