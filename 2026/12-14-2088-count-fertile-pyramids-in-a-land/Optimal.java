// 2088. Count Fertile Pyramids in a Land — OPTIMAL (dynamic programming)
// https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
// Idea: h = height of the tallest pyramid whose top is this cell.
//   Fill from the bottom row up: h = 1 + min(h of the three cells below), barren cell = 0.
//   A cell with height h is the top of h - 1 pyramids, so add h - 1.
//   Upside-down pyramids: run the same thing on the flipped grid.
// Time: O(m · n)   Space: O(n)
import java.util.*;

class Solution {
    public int countPyramids(int[][] grid) {
        return count(grid, false) + count(grid, true);
    }

    private int count(int[][] g, boolean flipped) {
        int m = g.length, n = g[0].length, total = 0;
        int[] below = new int[n];                        // heights of the row underneath
        for (int i = m - 1; i >= 0; i--) {               // bottom -> top
            int[] row = flipped ? g[m - 1 - i] : g[i];
            int[] cur = new int[n];
            for (int j = 0; j < n; j++) {
                if (row[j] == 0) continue;
                cur[j] = (j > 0 && j < n - 1) ? 1 + Math.min(below[j - 1], Math.min(below[j], below[j + 1])) : 1;
                total += cur[j] - 1;                     // each cell adds height minus one
            }
            below = cur;
        }
        return total;
    }
}

public class Optimal { // test harness: reads T cases from stdin, prints one answer per line
    public static void main(String[] a) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        while (t-- > 0) {
            int m = in.nextInt(), n = in.nextInt();
            int[][] g = new int[m][n];
            for (int i = 0; i < m; i++) for (int j = 0; j < n; j++) g[i][j] = in.nextInt();
            System.out.println(new Solution().countPyramids(g));
        }
    }
}
