# 1791. Find Center of Star Graph — Easy

**Daily problem:** Dec 31, 2026 · **Problem:** https://leetcode.com/problems/find-center-of-star-graph/
**Topic:** Node Degree · Graph Theory
**Video:** https://www.youtube.com/shorts/yr6m9FrsfJs

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (count every node's edges from scratch):** for each node, scan the whole edge list and count the edges
  it is in. The node that is in all `n - 1` edges is the center. That's `4 × 5 = 20` checks for the video's example, and
  up to about 10 billion for 100,000 nodes. `O(n²)` time, `O(1)` space.
- **Optimal (node degree):** an outer node has a degree of one, so it shows up in one edge and never again. Every edge
  touches the center, so any two edges share exactly one node: the center. Take the first edge `[u, v]`. If `u` is also
  in the second edge, the answer is `u`, otherwise it's `v`. For `[1,4], [4,2], [3,4], [5,4], [4,6]` the answer is `4`.
  `O(1)` time, `O(1)` space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p1791.py` runs all six on the examples plus 4,500 random stars and checks them against an independent
"which node is in every edge" check.
