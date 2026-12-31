// 1791. Find Center of Star Graph — OPTIMAL (Node Degree: compare two edges)
// https://leetcode.com/problems/find-center-of-star-graph/
// Idea: an outer node has a degree of one, so it shows up in one edge and never again. Every edge touches the center,
//   so the first two edges share exactly one node, and that node is the center.
// Time: O(1)   Space: O(1)
import java.util.*;

class Solution {
    public int findCenter(int[][] edges) {
        int u = edges[0][0], v = edges[0][1];          // the center is one of these two
        if (u == edges[1][0] || u == edges[1][1]) return u; // u shows up twice -> its degree is at least two
        return v;                                      // u is an outer node, so it must be v
    }
}

public class Optimal { // test harness: T, then T lines "u1 v1 u2 v2 ..."; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = Integer.parseInt(in.nextLine().trim());
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            String[] p = in.nextLine().trim().split(" ");
            int[][] edges = new int[p.length / 2][2];
            for (int i = 0; i < p.length; i++) edges[i / 2][i % 2] = Integer.parseInt(p[i]);
            out.append(new Solution().findCenter(edges)).append('\n');
        }
        System.out.print(out);
    }
}
