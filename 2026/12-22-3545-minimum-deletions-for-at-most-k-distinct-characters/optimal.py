# 3545. Minimum Deletions for At Most K Distinct Characters — OPTIMAL (Greedy: count, sort, drop the rarest)
# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Idea: count every letter. If there are d distinct letters and d > k, we must wipe out d - k of them.
#   Wiping a letter costs its count, so greedily wipe the rarest ones: sort the counts and add the smallest d - k.
# Time: O(n + d log d)   Space: O(d)  (d <= 26)
import sys
from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())    # how often each letter appears, rarest first
        extra = len(counts) - k                 # how many letters must go
        if extra <= 0:
            return 0
        return sum(counts[:extra])              # wipe out the rarest ones


if __name__ == "__main__":  # test harness: T cases of "s k"; prints one answer per line
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        s, k = data[p], int(data[p + 1]); p += 2
        print(Solution().minDeletion(s, k))
