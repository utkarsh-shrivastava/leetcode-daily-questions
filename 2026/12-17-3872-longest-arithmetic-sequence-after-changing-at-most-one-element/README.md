# 3872. Longest Arithmetic Sequence After Changing At Most One Element — Medium

**Daily problem:** Dec 17, 2026 · **Problem:** https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
**Topic:** Prefix & Suffix Arrays · Array, Enumeration
**Video:** https://www.youtube.com/shorts/JMefeqjhzEo

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (try every replacement):** for each element, only three new values are worth trying: continue the step
  of the two numbers before it, continue the step of the two numbers after it, or sit halfway between its neighbours.
  After each try, scan the whole array for the longest arithmetic stretch. About `3n` tries times `n` steps: `O(n²)`
  time, which is billions of steps for `n = 10⁵`.
- **Optimal (prefix & suffix arrays):** `left[i]` = length of the arithmetic stretch that ends at `i`, `right[i]` = the
  stretch that starts at `i`. Replacing `nums[i]` always extends one side by one. If the gap `nums[i + 1] − nums[i − 1]`
  is even, half of it is the step: the new number joins both neighbours, plus the whole stretch on each side that has
  that same step (a side with a different step only gives its nearest number). A few passes: `O(n)` time, `O(n)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p3872.py` runs all six on the examples and 3,500 random arrays and checks they agree with an independent
check that tries every possible replacement value.
