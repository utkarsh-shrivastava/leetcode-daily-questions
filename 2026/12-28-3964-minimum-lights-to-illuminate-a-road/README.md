# 3964. Minimum Lights to Illuminate a Road — Medium

**Daily problem:** Dec 28, 2026 · **Problem:** https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
**Topic:** Difference Array · Array, Prefix Sum
**Video:** https://www.youtube.com/shorts/i5FIMJ1qyeU

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (paint every spot):** take every bulb and walk over every spot it reaches, marking each one as lit.
  Then count the new bulbs the dark spots need. Overlapping bulbs paint the same spots again and again, so it's
  `O(n^2)` time, `O(n)` space.
- **Optimal (difference array):** each bulb writes just two marks, `+1` where its light starts and `-1` right after it
  ends. The running total says how many bulbs light each spot, so zero means dark. At a dark spot, the new bulb goes
  one step to the right, so it covers three spots, and we jump past all three. `O(n)` time, `O(n)` space.

Watch the edges: light stops at both ends of the road, and if the last spot is dark, its bulb goes right on it.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p3964.py` runs all six on the examples plus 3,000 random roads and checks them against an independent solver
that tries every possible set of new bulbs.
