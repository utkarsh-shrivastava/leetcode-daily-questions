# 3964. Minimum Lights to Illuminate a Road — OPTIMAL (Difference Array)
# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
# Idea: write two marks per bulb, +1 where its light starts and -1 right after it ends. The running total is
#   how many bulbs light each spot, so zero means dark. At a dark spot i, the new bulb goes one step to the
#   right (it covers i, i+1, i+2), then we jump past those three.
# Time: O(n)   Space: O(n)
import sys


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        marks = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                marks[max(0, i - v)] += 1               # the light starts here
                marks[min(n - 1, i + v) + 1] -= 1       # and has ended here
        total = [0] * n                                 # total[i] = how many bulbs light spot i
        running = 0
        for i in range(n):
            running += marks[i]
            total[i] = running
        bulbs = i = 0
        while i < n:
            if total[i] == 0:                           # dark: new bulb one step to the right
                bulbs += 1
                i += 3                                  # jump past the three spots it covers
            else:
                i += 1
        return bulbs


if __name__ == "__main__":  # test harness: T cases of "n" + n numbers; prints one answer per line
    data = [int(x) for x in sys.stdin.read().split()]
    p = 1
    for _ in range(data[0]):
        n = data[p]
        print(Solution().minLights(data[p + 1:p + 1 + n]))
        p += 1 + n
