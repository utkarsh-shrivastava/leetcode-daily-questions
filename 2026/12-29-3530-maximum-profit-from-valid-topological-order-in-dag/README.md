# 3530. Maximum Profit from Valid Topological Order in DAG — Hard

**Daily problem:** Dec 29, 2026 · **Problem:** https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
**Topic:** Bitmask DP · Graph, Topological Sort, Dynamic Programming
**Video:** https://www.youtube.com/shorts/W6XNKUI0cgs

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (try every valid order):** build the order one node at a time, always trying every node that is
  allowed next, and keep the best total. With no arrows that's `n!` orders: for `n = 22`, more than a billion trillion.
- **Optimal (bitmask DP):** two orders that placed the same nodes leave the same future: the same position comes next
  and the same nodes are allowed. So only *which* nodes are placed matters, one yes/no bit per node. `dp[mask]` =
  best profit after placing exactly those nodes. From each mask, add any allowed node at position
  `placed nodes + 1` and keep the bigger profit. `O(2^n · n)` time, `O(2^n)` space: about 4 million masks for `n = 22`.

Always taking the smallest allowed score is tempting, but it fails: with scores `[4, 1, 3, 6]` and arrows `0 → 1`,
`2 → 3` it gives 38, while the best order gives 39.

The Python solution adds one small shortcut to stay fast: among allowed nodes that point to exactly the same nodes,
only the smallest score needs to be tried.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p3530.py` runs all six on the examples and 3,000 random graphs and checks them against an independent check
that goes through every permutation.
