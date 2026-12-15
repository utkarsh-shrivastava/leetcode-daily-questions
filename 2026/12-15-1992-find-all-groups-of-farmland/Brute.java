// 1992. Find All Groups of Farmland — BRUTE FORCE (flood fill, like counting islands)
// https://leetcode.com/problems/find-all-groups-of-farmland/
// Idea: from every unvisited farmland cell, explore the whole group with depth-first search
//   and keep the smallest and largest row and column seen: those are the two corners.
//   It visits every cell and needs a visited grid. (Explicit stack: recursive DFS on a 300 x 300 farm
//   can go ~90,000 calls deep and overflow the stack.)
// Time: O(m · n)   Space: O(m · n)
import java.util.*;

class Solution {
    public int[][] findFarmland(int[][] land) {
        int m = land.length, n = land[0].length;
        boolean[][] seen = new boolean[m][n];
        List<int[]> groups = new ArrayList<>();
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) {
                if (land[r][c] != 1 || seen[r][c]) continue;
                int r1 = r, c1 = c, r2 = r, c2 = c;
                Deque<int[]> stack = new ArrayDeque<>();
                stack.push(new int[]{r, c});
                seen[r][c] = true;
                while (!stack.isEmpty()) {               // crawl through the whole group
                    int[] cur = stack.pop();
                    r1 = Math.min(r1, cur[0]); c1 = Math.min(c1, cur[1]);
                    r2 = Math.max(r2, cur[0]); c2 = Math.max(c2, cur[1]);
                    for (int[] d : dirs) {
                        int a = cur[0] + d[0], b = cur[1] + d[1];
                        if (a >= 0 && a < m && b >= 0 && b < n && land[a][b] == 1 && !seen[a][b]) {
                            seen[a][b] = true;
                            stack.push(new int[]{a, b});
                        }
                    }
                }
                groups.add(new int[]{r1, c1, r2, c2});
            }
        return groups.toArray(new int[0][]);
    }
}

public class Brute { // test harness: T cases of "m n" + rows; prints "k r1 c1 r2 c2 ..." per case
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
