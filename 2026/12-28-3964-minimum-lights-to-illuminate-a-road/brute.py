# 3964. Minimum Lights to Illuminate a Road — BRUTE FORCE (paint every spot)
# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
# Idea: take every bulb and walk over every spot it reaches, marking each one as lit.
#   Then go through the dark spots from left to right and count the new bulbs.
# Time: O(n^2) (one bulb can light the whole road)   Space: O(n)
import sys


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        lit = [False] * n
        for i, v in enumerate(lights):
            if v > 0:
                for j in range(max(0, i - v), min(n - 1, i + v) + 1):   # every spot this bulb reaches
                    lit[j] = True
        bulbs = i = 0
        while i < n:
            if lit[i]:
                i += 1
            else:                       # dark: a new bulb at i + 1 covers i, i + 1 and i + 2
                bulbs += 1
                i += 3
        return bulbs


if __name__ == "__main__":  # test harness: T cases of "n" + n numbers; prints one answer per line
    data = [int(x) for x in sys.stdin.read().split()]
    p = 1
    for _ in range(data[0]):
        n = data[p]
        print(Solution().minLights(data[p + 1:p + 1 + n]))
        p += 1 + n
