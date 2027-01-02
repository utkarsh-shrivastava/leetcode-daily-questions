# 1796. Second Largest Digit in a String — OPTIMAL (Running Maximum, top two)
# https://leetcode.com/problems/second-largest-digit-in-a-string/
# Idea: walk the string once and remember only two digits: the largest and the second largest so far.
#   A bigger digit takes first place and the old largest drops to second. A digit in between takes second place.
#   A digit equal to the largest changes nothing, so copies never count twice.
# Time: O(n) (one pass)   Space: O(1)
import sys


class Solution:
    def secondHighest(self, s: str) -> int:
        largest = second = -1                  # both places start empty
        for c in s:
            if not c.isdigit():                # letters are skipped
                continue
            d = int(c)
            if d > largest:                    # new largest: the old one drops to second
                second = largest
                largest = d
            elif second < d < largest:         # in between: takes second place
                second = d
        return second                          # still -1 if nobody took second place


if __name__ == "__main__":  # test harness: T, then T strings (one per line); prints one answer per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        print(Solution().secondHighest(line))
