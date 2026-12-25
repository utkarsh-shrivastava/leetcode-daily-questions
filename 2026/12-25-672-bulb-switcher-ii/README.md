# 672. Bulb Switcher II — Medium

**Daily problem:** Dec 25, 2026 · **Problem:** https://leetcode.com/problems/bulb-switcher-ii/
**Topic:** Bit Manipulation · Math, Bitmask, Simulation
**Video:** https://www.youtube.com/shorts/-51yDqPClK8

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (try every sequence of presses):** all bulbs start on. For every press, try all four buttons,
  simulate every sequence and store each final pattern in a set. For `n = 6`, `presses = 2` that's 4 × 4 = 16
  sequences for 7 patterns, but `presses` can be 1000, and 4^1000 is a number with 603 digits. Way too slow.
- **Optimal (bit manipulation: 16 button combos):** pressing a button twice undoes it, and the order doesn't matter,
  so each button is just one bit: pressed an odd number of times or not. That's only 16 combos. A combo that uses
  `k` buttons is possible when `k ≤ presses` and `presses − k` is even (the leftover presses cancel in pairs). Every
  button's pattern repeats every 6 bulbs, so apply each possible combo to the first `min(n, 6)` bulbs and count the
  different patterns with a set (some combos give the same pattern, e.g. buttons 2 + 3 = button 1).
  For `n = 6`, `presses = 2`: 6 two-button combos + `0000` → 7 patterns. `O(1)` time and space (16 × 6 steps).

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p672.py` runs all six on the examples, every case with `n ≤ 8` and `presses ≤ 5` and 400 random small cases,
checking them against an independent press-by-press search over reachable patterns; the three optimal solutions
are also checked on 460+ cases with `n` and `presses` up to 1000.
