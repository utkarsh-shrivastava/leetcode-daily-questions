// 1791. Find Center of Star Graph — BRUTE FORCE (count every node's edges from scratch)
// https://leetcode.com/problems/find-center-of-star-graph/
// Idea: take every node, scan the whole edge list, and count how many edges it is in.
//   The node that is in all n - 1 edges is the center.
// Time: O(n^2)   Space: O(1)
import java.util.*;

class Solution {
    public int findCenter(int[][] edges) {
        int n = edges.length + 1;
        for (int node = 1; node <= n; node++) {        // try every node
            int count = 0;
            for (int[] e : edges) {                    // scan the whole list for it
                if (e[0] == node || e[1] == node) count++;
            }
            if (count == n - 1) return node;           // in every edge -> it's the center
        }
        return -1;                                     // never happens: the input is always a star
    }
}

public class Brute { // test harness: T, then T lines "u1 v1 u2 v2 ..."; prints one answer per line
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
