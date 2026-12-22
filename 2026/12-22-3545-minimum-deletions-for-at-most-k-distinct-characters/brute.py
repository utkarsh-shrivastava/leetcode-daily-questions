# 3545. Minimum Deletions for At Most K Distinct Characters — BRUTE FORCE (try every set of letters to keep)
# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Idea: try every group of distinct letters we could keep. If the group has at most k letters, every other
#   letter must be deleted, so count those deletions and keep the smallest answer.
# Time: O(2^d * n) with d distinct letters   Space: O(d)
import sys


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        letters = sorted(set(s))
        d = len(letters)
        best = len(s)
        for mask in range(1 << d):                          # every group of letters to keep
            keep = {letters[i] for i in range(d) if mask >> i & 1}
            if len(keep) > k:                               # too many distinct letters left
                continue
            deleted = sum(1 for c in s if c not in keep)    # delete everything not kept
            best = min(best, deleted)
        return best


if __name__ == "__main__":  # test harness: T cases of "s k"; prints one answer per line
    data = sys.stdin.read().split(); p = 1
    for _ in range(int(data[0])):
        s, k = data[p], int(data[p + 1]); p += 2
        print(Solution().minDeletion(s, k))
