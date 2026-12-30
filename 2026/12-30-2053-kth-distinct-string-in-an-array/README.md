# 2053. Kth Distinct String in an Array — Easy

**Daily problem:** Dec 30, 2026 · **Problem:** https://leetcode.com/problems/kth-distinct-string-in-an-array/
**Topic:** Hash Map · Array, String, Counting
**Video:** https://www.youtube.com/shorts/hY5h8qTgjFk

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (count every string from scratch):** for each string, scan the whole list and count it. A count of one
  means it's distinct; the `k`-th distinct one is the answer. It passes with these limits, but it recounts the same
  strings: `5 × 7 = 35` checks for the video's example, and up to a million for 1,000 strings. `O(n²)` time.
- **Optimal (hash map):** pass 1 counts every string in a hash map. Pass 2 walks the list again in its original order:
  a string with a count of one takes one off `k`, and when `k` hits zero, that's the answer. If we run out of strings
  first, return `""`. For `[lemon, kiwi, mango, kiwi, apple, mango, grape]` and `k = 2` the answer is `apple`, after
  `7 + 5 = 12` steps. `O(n)` time, `O(n)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p2053.py` runs all six on the examples plus 4,500 random cases and checks them against an independent
first-position / last-position check.
