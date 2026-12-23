# 2262. Total Appeal of A String — Hard

**Daily problem:** Dec 23, 2026 · **Problem:** https://leetcode.com/problems/total-appeal-of-a-string/
**Topic:** Dynamic Programming · Hash Table, String
**Video:** https://www.youtube.com/shorts/Hl83OC8I4oE

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (every substring, grow a set):** pick every start, stretch the substring one letter at a time,
  keep a set of the letters seen and add the set's size each time. It's `O(n²)`: with `n = 10⁵` letters that's
  about 5 billion substrings, way too slow.
- **Optimal (DP: substrings ending here + last seen position):** keep the *end sum*, the total appeal of all
  substrings ending at the current letter. Every substring ending here is one that ended a step earlier plus this
  letter (or the letter on its own), and the letter only adds 1 to those that start after its last occurrence. So
  `gain = i − last[c]`, `endSum += gain`, `answer += endSum`. For `"abbca"`: gains 1, 2, 1, 4, 4 → end sums
  1, 3, 4, 8, 12 → total **28**. `O(n)` time, `O(1)` space (26 last positions).

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p2262.py` runs all six on the examples and 4,000 random strings (plus edge cases) and checks they agree with
an independent check that builds every substring and counts its distinct letters.
