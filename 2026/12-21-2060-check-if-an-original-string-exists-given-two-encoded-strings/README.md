# 2060. Check if an Original String Exists Given Two Encoded Strings — Hard

**Daily problem:** Dec 21, 2026 · **Problem:** https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
**Topic:** Dynamic Programming · String
**Video:** https://www.youtube.com/shorts/SzU9-2HdDj4

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (every reading of both strings):** a number like `123` can mean 1+2+3, 12+3, 1+23 or 123 hidden
  letters. Write out every reading of `s1` and of `s2` (blanks for hidden letters) and compare every pair: same
  length, and letters agree wherever both show one. Ten 3-digit groups already give `4^10` = 1,048,576 readings per
  string, so about a trillion pairs.
- **Optimal (dynamic programming on the gap):** the hidden letters don't matter, only where we are in each string and
  the gap: how many letters one is ahead of the other. Whoever is behind moves next. A letter fills one blank; a
  number tries 1, 2 or 3 digits and jumps that far. When the gap is zero, two letters must match. Both strings
  finished with gap zero means `true`. For `l123e` and `44` the gap goes 4, 3, 2, 0, 3, 1, 0.
- **Why remember:** `111` read as 1+11 or 11+1 lands on the same spot `(i, j, gap)`, so each spot is solved once. The
  gap stays between −999 and 999, so it's `O(n · m · 1000)` time and space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p2060.py` runs all six on about 6,000 cases and checks they agree; about 3,000 of those are also checked against
an independent list of every short word and all its encodings.
