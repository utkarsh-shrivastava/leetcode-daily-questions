# 1796. Second Largest Digit in a String — Easy

**Daily problem:** Jan 2, 2027 · **Problem:** https://leetcode.com/problems/second-largest-digit-in-a-string/
**Topic:** Running Maximum (top two) · Hash Table, String
**Video:** https://www.youtube.com/shorts/MR3t5mFP5PM

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (sort every digit):** pull out all the digits, sort them from biggest to smallest, and walk down until
  the value changes. It passes with these limits, but it puts every digit in order when we only need two of them.
  `O(n log n)` time, `O(n)` space.
- **Optimal (running maximum, top two):** walk the string once and keep only the largest and the second largest digit.
  A bigger digit takes first place and the old largest drops to second; a digit in between takes second place; a copy
  of the largest changes nothing. Both start at `-1`, so "no answer" needs no extra code. For `k4b9f69a2` the answer is
  `6`. `O(n)` time, `O(1)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p1796.py` runs all six on the examples plus 4,500 random cases and checks them against an independent
distinct-digits check.
