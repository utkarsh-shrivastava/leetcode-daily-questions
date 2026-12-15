# 1992. Find All Groups of Farmland — Medium

**Daily problem:** Dec 15, 2026 · **Problem:** https://leetcode.com/problems/find-all-groups-of-farmland/
**Topic:** Matrix Traversal · Array, Matrix
**Video:** https://www.youtube.com/shorts/Sawac-F5lk8

## Try it yourself first
Watch the Short for the idea, then code it before you open these files.

## The idea
- **Brute force (flood fill):** treat it like counting islands. From every unvisited farmland cell, explore the
  whole group with DFS and keep the smallest and largest row and column. Works, but it visits every cell, needs a
  visited grid, and a recursive DFS on a 300 × 300 farm goes 90,000 calls deep. `O(m·n)` time, `O(m·n)` space.
- **Optimal (find the corners):** every group is a rectangle, so two corners describe it. Scan row by row; a cell is a
  top-left corner if it is farmland and the cells above and to its left are not. Walk right and walk down until the
  farmland ends to get the bottom-right corner. Every other cell is skipped, no visited grid. `O(m·n)` time, `O(1)`
  extra space.

## Code
| | Python | Java | C++ |
|---|---|---|---|
| Brute force | [brute.py](brute.py) | [Brute.java](Brute.java) | [brute.cpp](brute.cpp) |
| Optimal | [optimal.py](optimal.py) | [Optimal.java](Optimal.java) | [optimal.cpp](optimal.cpp) |

Each file has the LeetCode `Solution` class (paste it into LeetCode) plus a small `main` used by the tests.
`test_p1992.py` runs all six on the examples and 3,000 random farms and checks they agree.
