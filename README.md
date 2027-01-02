# Leetcode Daily questions

The LeetCode **Daily Problem**, every day: brute force and optimal solutions in **Python, Java and C++**.

These are the answer key for the **Code & Scale** YouTube Shorts ([@codenscale](https://www.youtube.com/@codenscale)).
Each Short explains the question with an example, the brute force, the topic, and the optimal idea, then it's
**your turn**: try to code it yourself first, and come here only if you get stuck.

## Problems
| Date | # | Problem | Difficulty | Topic | Solutions |
|---|---|---|---|---|---|
| 2027-01-02 | 1796 | [Second Largest Digit in a String](https://leetcode.com/problems/second-largest-digit-in-a-string/) | Easy | Running Maximum | [code](2027/01-02-1796-second-largest-digit-in-a-string) |
| 2027-01-01 | 278 | [First Bad Version](https://leetcode.com/problems/first-bad-version/) | Easy | Binary Search | [code](2027/01-01-278-first-bad-version) |
| 2026-12-31 | 1791 | [Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/) | Easy | Node Degree | [code](2026/12-31-1791-find-center-of-star-graph) |
| 2026-12-30 | 2053 | [Kth Distinct String in an Array](https://leetcode.com/problems/kth-distinct-string-in-an-array/) | Easy | Hash Map | [code](2026/12-30-2053-kth-distinct-string-in-an-array) |
| 2026-12-29 | 3530 | [Maximum Profit from Valid Topological Order in DAG](https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/) | Hard | Bitmask DP | [code](2026/12-29-3530-maximum-profit-from-valid-topological-order-in-dag) |
| 2026-12-28 | 3964 | [Minimum Lights to Illuminate a Road](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/) | Medium | Difference Array | [code](2026/12-28-3964-minimum-lights-to-illuminate-a-road) |
| 2026-12-27 | 3894 | [Traffic Signal Color](https://leetcode.com/problems/traffic-signal-color/) | Easy | Range Check | [code](2026/12-27-3894-traffic-signal-color) |
| 2026-12-26 | 3842 | [Toggle Light Bulbs](https://leetcode.com/problems/toggle-light-bulbs/) | Easy | Hash Set | [code](2026/12-26-3842-toggle-light-bulbs) |
| 2026-12-25 | 672 | [Bulb Switcher II](https://leetcode.com/problems/bulb-switcher-ii/) | Medium | Bit Manipulation | [code](2026/12-25-672-bulb-switcher-ii) |
| 2026-12-24 | 319 | [Bulb Switcher](https://leetcode.com/problems/bulb-switcher/) | Medium | Math | [code](2026/12-24-319-bulb-switcher) |
| 2026-12-23 | 2262 | [Total Appeal of A String](https://leetcode.com/problems/total-appeal-of-a-string/) | Hard | Dynamic Programming | [code](2026/12-23-2262-total-appeal-of-a-string) |
| 2026-12-22 | 3545 | [Minimum Deletions for At Most K Distinct Characters](https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/) | Easy | Greedy | [code](2026/12-22-3545-minimum-deletions-for-at-most-k-distinct-characters) |
| 2026-12-21 | 2060 | [Check if an Original String Exists Given Two Encoded Strings](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/) | Hard | Dynamic Programming | [code](2026/12-21-2060-check-if-an-original-string-exists-given-two-encoded-strings) |
| 2026-12-20 | 2104 | [Sum of Subarray Ranges](https://leetcode.com/problems/sum-of-subarray-ranges/) | Medium | Monotonic Stack | [code](2026/12-20-2104-sum-of-subarray-ranges) |
| 2026-12-19 | 1961 | [Check If String Is a Prefix of Array](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/) | Easy | Two Pointers | [code](2026/12-19-1961-check-if-string-is-a-prefix-of-array) |
| 2026-12-18 | 3500 | [Minimum Cost to Divide Array Into Subarrays](https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/) | Hard | Dynamic Programming | [code](2026/12-18-3500-minimum-cost-to-divide-array-into-subarrays) |
| 2026-12-17 | 3872 | [Longest Arithmetic Sequence After Changing At Most One Element](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/) | Medium | Prefix & Suffix Arrays | [code](2026/12-17-3872-longest-arithmetic-sequence-after-changing-at-most-one-element) |
| 2026-12-16 | 3738 | [Longest Non-Decreasing Subarray After Replacing at Most One Element](https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/) | Medium | Prefix & Suffix Arrays | [code](2026/12-16-3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element) |
| 2026-12-15 | 1992 | [Find All Groups of Farmland](https://leetcode.com/problems/find-all-groups-of-farmland/) | Medium | Matrix Traversal | [code](2026/12-15-1992-find-all-groups-of-farmland) |
| 2026-12-14 | 2088 | [Count Fertile Pyramids in a Land](https://leetcode.com/problems/count-fertile-pyramids-in-a-land/) | Hard | Dynamic Programming | [code](2026/12-14-2088-count-fertile-pyramids-in-a-land) |

## How each folder is laid out
- `brute.py` · `Brute.java` · `brute.cpp`: the brute force from the video
- `optimal.py` · `Optimal.java` · `optimal.cpp`: the optimal solution, with comments matching the video's steps
- `test_*.py`: runs all six on the examples and thousands of random cases and checks they agree
  (`python3 test_*.py`, needs Python 3, a JDK and g++/clang++)
- `README.md`: the idea, complexity and links

Each file has the LeetCode `Solution` class, so you can paste it straight into LeetCode.
