# 3545. Minimum Deletions for At Most K Distinct Characters — Easy

**Daily problem:** Dec 22, 2026 · **Problem:** https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
**Topic:** Greedy · Hash Table, Counting, Sorting
**Video:** https://www.youtube.com/shorts/3ic0Ahh8VdM

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (every group of letters to keep):** try every group of the distinct letters we could keep. If a
  group has at most `k` letters, every other letter has to be deleted, so count those deletions and keep the
  smallest. It works (and passes, since `s` has at most 16 letters), but with `d` distinct letters there are `2^d`
  groups and each one scans the whole string: 16 different letters already make 65,536 groups.
- **Optimal (greedy: count, sort, drop the rarest):** deleting a letter costs exactly how many times it shows up.
  If there are `d` distinct letters and `d > k`, exactly `d − k` of them must go, so wipe out the rarest ones:
  sort the counts and add up the smallest `d − k`. For `"dabdbcadbd"`, `k = 2`: counts 4, 3, 2, 1 → sorted
  1, 2, 3, 4 → 4 − 2 = 2 must go → 1 + 2 = 3. `O(n)` time (sorting at most 26 counts), `O(1)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p3545.py` runs all six on the examples and 4,000 random strings (plus edge cases) and checks they agree with
an independent check that tries every set of letters to keep.
