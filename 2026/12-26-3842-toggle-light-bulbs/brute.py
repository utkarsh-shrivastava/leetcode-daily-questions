# 3842. Toggle Light Bulbs — BRUTE FORCE (count every bulb)
# https://leetcode.com/problems/toggle-light-bulbs/
# Idea: for every bulb from 1 to 100, scan the whole list and count how many times its number shows up.
#   Every time it shows up we flip it, and it starts off, so an odd count means the bulb is on in the end.
# Time: O(100 * n)   Space: O(1) besides the answer
import sys
from typing import List


class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        on = []
        for bulb in range(1, 101):              # every bulb from 1 to 100
            count = 0
            for b in bulbs:                     # scan the whole list for it
                if b == bulb:
                    count += 1
            if count % 2 == 1:                  # flipped an odd number of times -> on
                on.append(bulb)
        return on                               # already in ascending order


if __name__ == "__main__":  # test harness: T, then T lines "n b1 .. bn"; prints one list per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        print(*Solution().toggleLightBulbs([int(x) for x in line.split()[1:]]))
