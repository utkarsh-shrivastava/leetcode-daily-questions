# 672. Bulb Switcher II — BRUTE FORCE (try every sequence of presses)
# https://leetcode.com/problems/bulb-switcher-ii/
# Idea: all n bulbs start on. For each of the `presses` presses, try all four buttons, so we walk through every
#   sequence of presses (4 to the power of presses of them), simulate each one, and count the different statuses.
# Time: O(4^presses * presses * n)   Space: O(4^presses * n) in the worst case for the set
import sys


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        def press(bulbs, button):                    # bulbs[j] is bulb j+1
            out = list(bulbs)
            for j in range(n):
                label = j + 1
                if (button == 1
                        or (button == 2 and label % 2 == 0)
                        or (button == 3 and label % 2 == 1)
                        or (button == 4 and label % 3 == 1)):
                    out[j] = not out[j]
            return tuple(out)

        seen = set()

        def go(bulbs, left):                         # try every button for every press left
            if left == 0:
                seen.add(bulbs)                      # one finished sequence -> one status
                return
            for button in (1, 2, 3, 4):
                go(press(bulbs, button), left - 1)

        go(tuple([True] * n), presses)               # all bulbs start on
        return len(seen)


if __name__ == "__main__":  # test harness: T cases "n presses"; prints one answer per line
    data = sys.stdin.read().split()
    for k in range(int(data[0])):
        print(Solution().flipLights(int(data[1 + 2 * k]), int(data[2 + 2 * k])))
