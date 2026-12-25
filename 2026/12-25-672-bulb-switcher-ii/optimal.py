# 672. Bulb Switcher II — OPTIMAL (Bit Manipulation: 16 button combos)
# https://leetcode.com/problems/bulb-switcher-ii/
# Idea: pressing a button twice undoes it, and the order of presses doesn't matter. So all that counts is whether
#   each button was pressed an odd number of times: four bits, sixteen combos. A combo that uses k buttons is
#   possible when k <= presses and k has the same parity as presses (the extra presses cancel in pairs).
#   Every button's pattern repeats every six bulbs, so only the first min(n, 6) bulbs matter. Apply each possible
#   combo and put the status in a set (some combos give the same status, e.g. buttons 2 + 3 = button 1).
# Time: O(1) (16 combos x 6 bulbs)   Space: O(1)
import sys


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        m = min(n, 6)                                # the pattern repeats every 6 bulbs
        statuses = set()
        for mask in range(16):                       # bit b set = button b+1 pressed an odd number of times
            used = bin(mask).count("1")
            if used > presses or (presses - used) % 2 == 1:
                continue                             # can't make this combo with exactly `presses` presses
            status = 0                               # bit j set = bulb j+1 is off
            for j in range(m):
                label = j + 1
                flips = 0
                if mask & 1: flips += 1                          # button 1: all
                if mask & 2 and label % 2 == 0: flips += 1       # button 2: even
                if mask & 4 and label % 2 == 1: flips += 1       # button 3: odd
                if mask & 8 and label % 3 == 1: flips += 1       # button 4: 1, 4, 7, ...
                if flips % 2 == 1:
                    status |= 1 << j
            statuses.add(status)
        return len(statuses)


if __name__ == "__main__":  # test harness: T cases "n presses"; prints one answer per line
    data = sys.stdin.read().split()
    for k in range(int(data[0])):
        print(Solution().flipLights(int(data[1 + 2 * k]), int(data[2 + 2 * k])))
