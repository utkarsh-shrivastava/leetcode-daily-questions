# 3500. Minimum Cost to Divide Array Into Subarrays — Hard

**Daily problem:** Dec 18, 2026 · **Problem:** https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
**Topic:** Dynamic Programming · Array, Prefix Sum
**Video:** https://www.youtube.com/shorts/zJqxXvCI3sw

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (try every way to cut):** every gap between two neighbours is either a cut or not, so there are
  `2^(n−1)` ways to divide the array. Price each piece straight from the formula and keep the cheapest total.
  `O(2^n · n)` time: with `n = 1000` that's `2^999` ways, far too many.
- **Optimal (dynamic programming on suffixes):** the `k × piece number` part is the trick. A piece's number is the
  cuts before it plus one, so every cut adds `k ×` all the cost to its right. That means a piece starting at `i`
  simply pays `k × cost(i → end)` and never needs its number. Now `dp[i]` = cheapest way to divide the suffix from
  `i`: try every end `j`, pay `prefixNums[j] × cost(i..j) + k × cost(i → end)`, and add `dp[j + 1]`.
  With prefix sums that's `O(n²)` time (about a million steps for `n = 1000`), `O(n)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p3500.py` runs all six on the examples and 3,000 random arrays and checks they agree with an independent
check that tracks each piece's number directly.
