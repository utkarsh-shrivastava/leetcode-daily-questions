# 3894. Traffic Signal Color — Easy

**Daily problem:** Dec 27, 2026 · **Problem:** https://leetcode.com/problems/traffic-signal-color/
**Topic:** Range Check · Math, String, Simulation
**Video:** https://www.youtube.com/shorts/pCv8uIPfWow

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (compare with every second):** write down every second that has a color (0, 30, then 31 to 90) and
  compare the timer with them one by one. It passes with these limits, but finding 60 takes 32 checks, and an
  invalid timer like 95 gets compared with all 62.
- **Optimal (range check):** the red seconds have no gaps, so only the two edges matter. Check the exact matches
  (0 and 30), then check if the timer is above 30 and at most 90. Anything else is invalid.
  At most four comparisons: `O(1)` time, `O(1)` space.

Watch the edges: 30 is orange (not red), 90 is still red, and 91 is invalid.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p3894.py` runs all six on every timer from 0 to 1000 plus 2,000 random ones and checks them against an
independent lookup table.
