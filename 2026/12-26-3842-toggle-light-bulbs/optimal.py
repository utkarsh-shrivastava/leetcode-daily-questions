# 3842. Toggle Light Bulbs — OPTIMAL (Hash Set)
# https://leetcode.com/problems/toggle-light-bulbs/
# Idea: keep a set that holds only the bulbs that are on. Walk the list once: if the number is already in the set,
#   the bulb is on, so remove it; if it's not, add it. Then sort what's left in the set.
# Time: O(n log n) (one pass with O(1) average set operations, plus the sort)   Space: O(n)
import sys
from typing import List


class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        on = set()                              # only the bulbs that are on; all start off
        for b in bulbs:                         # one pass over the list
            if b in on:
                on.remove(b)                    # it's on -> switch it off
            else:
                on.add(b)                       # it's off -> switch it on
        return sorted(on)                       # ascending order


if __name__ == "__main__":  # test harness: T, then T lines "n b1 .. bn"; prints one list per line
    lines = sys.stdin.read().splitlines()
    for line in lines[1:int(lines[0]) + 1]:
        print(*Solution().toggleLightBulbs([int(x) for x in line.split()[1:]]))
