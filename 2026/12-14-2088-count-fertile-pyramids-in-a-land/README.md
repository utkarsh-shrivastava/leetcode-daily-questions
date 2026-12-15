# 2088. Count Fertile Pyramids in a Land — Hard

**Daily problem:** Dec 14, 2026 · **Problem:** https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
**Topic:** Dynamic Programming · Array, Matrix
**Video:** —

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force:** take every cell as the top, grow the pyramid row by row and check every cell inside it.
  It re-checks the same cells again and again. `O(m·n·min(m,n)²)`
- **Optimal:** a big pyramid is just smaller pyramids stacked together. Store, for every cell, the height of the
  tallest pyramid starting there, filling from the bottom row up: `h = 1 + min(↙, ↓, ↘)`, barren = 0.
  A cell of height `h` is the top of `h − 1` pyramids, so add `h − 1`. Repeat on the flipped grid for the
  upside-down ones. `O(m·n)` time, `O(n)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p2088.py` runs all six on the examples and 3,000 random grids and checks they agree.
