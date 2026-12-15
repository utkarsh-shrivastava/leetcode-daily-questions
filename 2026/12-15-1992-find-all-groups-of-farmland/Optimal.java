// 1992. Find All Groups of Farmland — OPTIMAL (smart matrix scan: find the corners)
// https://leetcode.com/problems/find-all-groups-of-farmland/
// Idea: every group is a rectangle, so it is fully described by two corners.
//   Scan row by row. A cell is a TOP-LEFT corner if it is farmland and the cell above and the cell to its left
//   are not. From there, walk right and walk down until the farmland ends: that is the bottom-right.
//   Every other cell of a group has farmland above or to its left, so it is skipped with no visited grid.
// Time: O(m · n)   Space: O(1) extra (besides the answer)
import java.util.*;

class Solution {
    public int[][] findFarmland(int[][] land) {
        int m = land.length, n = land[0].length;
        List<int[]> groups = new ArrayList<>();
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) {
                if (land[r][c] == 0) continue;
                if ((r > 0 && land[r - 1][c] == 1) || (c > 0 && land[r][c - 1] == 1)) continue; // not a top-left corner
                int r2 = r, c2 = c;
                while (c2 + 1 < n && land[r][c2 + 1] == 1) c2++;   // walk right
                while (r2 + 1 < m && land[r2 + 1][c] == 1) r2++;   // walk down
                groups.add(new int[]{r, c, r2, c2});
            }
        return groups.toArray(new int[0][]);
    }
}

public class Optimal { // test harness: T cases of "m n" + rows; prints "k r1 c1 r2 c2 ..." per case
    public static void main(String[] a) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int m = in.nextInt(), n = in.nextInt();
            int[][] g = new int[m][n];
            for (int i = 0; i < m; i++) for (int j = 0; j < n; j++) g[i][j] = in.nextInt();
            int[][] res = new Solution().findFarmland(g);
            out.append(res.length);
            for (int[] grp : res) for (int x : grp) out.append(' ').append(x);
            out.append('\n');
        }
        System.out.print(out);
    }
}
