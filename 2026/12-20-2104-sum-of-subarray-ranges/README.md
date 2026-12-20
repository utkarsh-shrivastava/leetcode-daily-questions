# 2104. Sum of Subarray Ranges — Medium

**Daily problem:** Dec 20, 2026 · **Problem:** https://leetcode.com/problems/sum-of-subarray-ranges/
**Topic:** Monotonic Stack · Array, Stack
**Video:** https://www.youtube.com/shorts/pTdZ-EeWXOU

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (every subarray):** pick every start, stretch the end one step at a time, and keep the running
  largest and smallest. Each subarray adds largest minus smallest. It works (and passes for `n ≤ 1000`), but there
  are `n(n+1)/2` subarrays, so it's `O(n²)` time: 1,000 numbers already make 500,500 subarrays.
- **Optimal (monotonic stack, count each number's share):** the sum of all ranges = the sum of every subarray's
  largest minus the sum of every subarray's smallest. Flip the question: in how many subarrays is `nums[i]` the
  largest? It can reach `left` places to the left and `right` places to the right before a bigger number blocks it,
  so it adds `nums[i] × left × right`. A stack that only goes down finds both walls for every number in one pass
  (when a bigger number arrives it pops the smaller ones: it is their right wall, the one below them their left
  wall). Repeat for the smallest and subtract. For `[3, 1, 2, 4]`: 30 − 17 = 13. `O(n)` time, `O(n)` space.
- **Ties:** a number stops at a bigger one on its left but at a bigger-or-equal one on its right, so a subarray
  with two equal largest numbers is counted once.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p2104.py` runs all six on the examples and 4,000 random cases (plus edge cases with ±10⁹) and checks they
agree with an independent check that lists every subarray.
