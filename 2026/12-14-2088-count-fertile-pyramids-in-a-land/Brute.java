// 2088. Count Fertile Pyramids in a Land — BRUTE FORCE
// https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
// Idea: try every cell as the top, grow the pyramid row by row, and check every cell inside it.
// Time: O(m · n · min(m, n)^2)   Space: O(1)
import java.util.*;

class Solution {
    public int countPyramids(int[][] grid) {
        return count(grid, false) + count(grid, true); // upside-down = same count on the flipped grid
    }

    private int count(int[][] g, boolean flipped) {
        int m = g.length, n = g[0].length, total = 0;
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++)
                for (int h = 2; r + h - 1 < m && c - (h - 1) >= 0 && c + (h - 1) < n; h++) {
                    boolean ok = true;                   // check every cell of the pyramid of height h
                    for (int k = r; k < r + h && ok; k++)
                        for (int j = c - (k - r); j <= c + (k - r) && ok; j++)
                            ok = cell(g, k, j, flipped) == 1;
                    if (!ok) break;                      // a barren cell inside: taller ones fail too
                    total++;
                }
        return total;
    }

    private int cell(int[][] g, int r, int c, boolean flipped) {
        return flipped ? g[g.length - 1 - r][c] : g[r][c];
    }
}

public class Brute { // test harness: reads T cases from stdin, prints one answer per line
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
