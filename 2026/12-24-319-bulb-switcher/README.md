# 319. Bulb Switcher — Medium

**Daily problem:** Dec 24, 2026 · **Problem:** https://leetcode.com/problems/bulb-switcher/
**Topic:** Math · Brainteaser
**Video:** https://www.youtube.com/shorts/sGNgd4qenA4

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (simulate every round):** line up `n` bulbs, all off. In round `i`, flip every `i`-th bulb, then
  count the bulbs still on. For `n = 10` that's only 27 flips, but the work grows like `n log n`: with `n` up to
  `10^9` it's about 2 × 10^10 flips (and a billion-bulb array), way too slow.
- **Optimal (math: count the perfect squares):** bulb `k` is flipped once for every divisor of `k`. Divisors come in
  pairs (6 = 1 × 6 = 2 × 3), so most bulbs get an even number of flips and end up off. A perfect square has one
  divisor that pairs with itself (9 = 3 × 3), so it gets an odd number of flips and stays on. So the answer is how
  many perfect squares are ≤ `n`: `⌊√n⌋`. For `n = 10`: bulbs 1, 4, 9 → 3. `O(1)` time and space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p319.py` runs all six on the examples, every `n` from 0 to 200 and 2,000 random `n` up to 600, checking them
against an independent divisor count; the Java and C++ optimal solutions are also checked on 3,000+ huge `n` up to
`10^9` (including perfect squares and one below them) against Python's exact integer square root.
