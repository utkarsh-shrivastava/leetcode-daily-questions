# 319. Bulb Switcher — OPTIMAL (Math: count the perfect squares)
# https://leetcode.com/problems/bulb-switcher/
# Idea: bulb k is flipped once for every divisor of k. Divisors come in pairs (2 x 6 = 12), so the count is
#   even and the bulb ends off... unless k is a perfect square (4 x 4 = 16 pairs with itself), giving an odd count.
#   So only the perfect squares stay on, and there are floor(sqrt(n)) of them up to n.
# Time: O(1)   Space: O(1)
import math
import sys


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)                      # 1, 4, 9, ... up to n: floor of the square root


if __name__ == "__main__":  # test harness: T values of n; prints one answer per line
    data = sys.stdin.read().split()
    for k in range(int(data[0])):
        print(Solution().bulbSwitch(int(data[1 + k])))
