# 1961. Check If String Is a Prefix of Array — Easy

**Daily problem:** Dec 19, 2026 · **Problem:** https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
**Topic:** Two Pointers · Array, String
**Video:** https://www.youtube.com/shorts/pDFfAJz0WxE

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (build every prefix string):** there are only `n` prefix strings: the first word, the first two
  glued together, the first three, and so on. Build each one from scratch and compare it with `s`. It works, but
  the same letters get copied again and again: `O(n · L)` time, where `L` is the total length of the words
  (with 100 words of 20 letters that's 101,000 letter copies).
- **Optimal (two pointers):** never build the glued string. One pointer walks along `s`, the other walks through
  the words letter by letter. A letter that differs, or `s` running out in the middle of a word, means `false`.
  If `s` ends exactly where a word ends, the answer is `true`. One pass: `O(len(s))` time, `O(1)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p1961.py` runs all six on the examples and 4,000 random cases and checks they agree with an independent
check that joins the first `k` words directly.
