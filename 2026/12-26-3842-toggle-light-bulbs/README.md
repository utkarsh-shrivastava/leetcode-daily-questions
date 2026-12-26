# 3842. Toggle Light Bulbs — Easy

**Daily problem:** Dec 26, 2026 · **Problem:** https://leetcode.com/problems/toggle-light-bulbs/
**Topic:** Hash Set · Array, Hash Table, Simulation
**Video:** https://www.youtube.com/shorts/9ulxW0Nn18A

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (count every bulb):** for each bulb from 1 to 100, scan the whole list and count how often it shows
  up. An odd count means it ends up on. It passes with these limits, but it reads the list 100 times:
  `100 × 7 = 700` checks for the 7 numbers in the video's example. `O(100 · n)` time.
- **Optimal (hash set):** keep a set with only the bulbs that are on. Walk the list once: if the number is in the
  set, remove it (the bulb goes off); if not, add it (the bulb goes on). Then sort what's left.
  For `[40, 10, 30, 10, 20, 40, 10]` the set ends as `{30, 20, 10}` → `[10, 20, 30]`.
  `O(n log n)` time because of the sort, `O(n)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p3842.py` runs all six on the examples plus 4,000 random cases and checks them against an independent
switch-by-switch simulation.
