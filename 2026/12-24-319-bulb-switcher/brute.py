# 319. Bulb Switcher — BRUTE FORCE (simulate every round)
# https://leetcode.com/problems/bulb-switcher/
# Idea: line up n bulbs, all off. In round i, flip every i-th bulb. After n rounds, count the bulbs that are on.
# Time: O(n log n) flips (n/1 + n/2 + ... + n/n)   Space: O(n)
import sys


class Solution:
    def bulbSwitch(self, n: int) -> int:
        on = [False] * (n + 1)                    # bulbs 1..n, all off
        for i in range(1, n + 1):                 # round i
            for bulb in range(i, n + 1, i):       # flip every i-th bulb
                on[bulb] = not on[bulb]
        return sum(on)                            # how many are still on


if __name__ == "__main__":  # test harness: T values of n; prints one answer per line
    data = sys.stdin.read().split()
    for k in range(int(data[0])):
        print(Solution().bulbSwitch(int(data[1 + k])))
