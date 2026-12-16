# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element — Medium

**Daily problem:** Dec 16, 2026 · **Problem:** https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
**Topic:** Prefix & Suffix Arrays · Array, Dynamic Programming
**Video:** https://www.youtube.com/shorts/5FOJ8A5CwD8

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (try every replacement):** replace each element in turn with one of its neighbours' values (that's
  always the best choice), then scan the whole array for the longest non-decreasing run. `n` tries times `n` steps:
  `O(n²)` time, which is billions of steps for `n = 10⁵`.
- **Optimal (prefix & suffix arrays):** `left[i]` = length of the non-decreasing run that ends at `i`, `right[i]` =
  the run that starts at `i`. Replacing `nums[i]` glues the run ending at `i − 1` to the run starting at `i + 1` when
  `nums[i − 1] ≤ nums[i + 1]`, giving `left[i − 1] + 1 + right[i + 1]`; otherwise it still extends one side by one.
  Two passes to fill the arrays, one pass to try every spot: `O(n)` time, `O(n)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p3738.py` runs all six on the examples and 3,050 random arrays and checks they agree with an independent
check that tries every possible replacement value.
