# 278. First Bad Version — Easy

**Daily problem:** Jan 1, 2027 · **Problem:** https://leetcode.com/problems/first-bad-version/
**Topic:** Binary Search · Interactive
**Video:** https://www.youtube.com/shorts/u3zS3FRkpKs

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (check every version in order):** start at version 1 and check them one by one until one is bad. That's
  `6` checks for the video's example (`n = 8`, first bad version `6`), and up to about 2 billion for the largest `n`.
  `O(n)` time, `O(1)` space.
- **Optimal (binary search):** all the good versions come first, then all the bad ones, so one check in the middle rules
  out half of them. If the middle is good, the answer is after it (`low = mid + 1`). If it's bad, the answer is the
  middle or something before it (`high = mid`, because the middle itself could be the first bad one). When `low` and
  `high` meet, that's the answer. The example takes `3` checks (4, 6, 5), and the largest `n` takes at most `31`.
  `O(log n)` time, `O(1)` space.
- **Watch out:** `low + high` can overflow an `int` in Java and C++, so use `low + (high - low) / 2`.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` and a stand-in for
`isBadVersion`, both used only by the tests. `test_p278.py` runs all six on the examples, every small case up to
`n = 60` and 2,000 random ones, and the optimal solutions also on 2,006 huge cases near the `int` limit.
