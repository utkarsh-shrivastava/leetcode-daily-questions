# 3894. Traffic Signal Color — BRUTE FORCE (compare with every second)
# https://leetcode.com/problems/traffic-signal-color/
# Idea: write down every second that has a color (0, 30, then 31 all the way to 90) and compare the timer
#   with them one by one. If none of them match, the timer is invalid.
# Time: O(k) for the k = 62 seconds that have a color   Space: O(k)
import sys


class Solution:
    def trafficSignal(self, timer: int) -> str:
        colored = [(0, "Green"), (30, "Orange")]
        for second in range(31, 91):            # every red second: 31, 32, ..., 90
            colored.append((second, "Red"))
        for second, color in colored:           # compare them one by one
            if timer == second:
                return color
        return "Invalid"                        # matched nothing


if __name__ == "__main__":  # test harness: T, then T timers; prints one color per line
    data = [int(x) for x in sys.stdin.read().split()]
    for timer in data[1:data[0] + 1]:
        print(Solution().trafficSignal(timer))
