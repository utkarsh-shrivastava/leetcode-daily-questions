# 3894. Traffic Signal Color — OPTIMAL (Range Check)
# https://leetcode.com/problems/traffic-signal-color/
# Idea: the red seconds sit side by side with no gaps, so only the two edges matter. Check the exact matches
#   (0 and 30), then check if the timer is above 30 and at most 90. Anything else is invalid.
# Time: O(1) (at most four comparisons)   Space: O(1)
import sys


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:                          # exact match
            return "Green"
        if timer == 30:                         # exact match, so 30 itself is not red
            return "Orange"
        if timer > 30 and timer <= 90:          # inside the range; 90 is included
            return "Red"
        return "Invalid"                        # fell through every rule


if __name__ == "__main__":  # test harness: T, then T timers; prints one color per line
    data = [int(x) for x in sys.stdin.read().split()]
    for timer in data[1:data[0] + 1]:
        print(Solution().trafficSignal(timer))
