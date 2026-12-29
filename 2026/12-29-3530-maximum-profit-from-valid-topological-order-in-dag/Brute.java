// 3530. Maximum Profit from Valid Topological Order in DAG — BRUTE FORCE (try every valid order)
// https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
// Idea: build the order one node at a time. At every step, try every node whose arrows are all satisfied,
//   give it the next position (score * position), and go on until all nodes are placed. Keep the best total.
// Time: O(n! * n) in the worst case (no edges)   Space: O(n)
import java.util.*;

class Solution {
    private int n;
    private int[] score;
    private List<List<Integer>> before;                    // before.get(v) = nodes that must come before v
    private boolean[] placed;

    public int maxProfit(int n, int[][] edges, int[] score) {
        this.n = n;
        this.score = score;
        before = new ArrayList<>();
        for (int i = 0; i < n; i++) before.add(new ArrayList<>());
        for (int[] e : edges) before.get(e[1]).add(e[0]);
        placed = new boolean[n];
        return go(1);
    }

    private int go(int position) {                         // best profit from this position to the end
        if (position > n) return 0;
        int best = 0;
        for (int v = 0; v < n; v++) {                      // try every node that is allowed next
            if (placed[v] || !allowed(v)) continue;
            placed[v] = true;
            best = Math.max(best, score[v] * position + go(position + 1));
            placed[v] = false;                             // undo, and try the next one
        }
        return best;
    }

    private boolean allowed(int v) {
        for (int u : before.get(v)) if (!placed[u]) return false;
        return true;
    }
}

public class Brute { // test harness: T cases of "n m" + score + m edges; prints the answer per case
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int n = in.nextInt(), m = in.nextInt();
            int[] score = new int[n];
            for (int i = 0; i < n; i++) score[i] = in.nextInt();
            int[][] edges = new int[m][2];
            for (int[] e : edges) { e[0] = in.nextInt(); e[1] = in.nextInt(); }
            out.append(new Solution().maxProfit(n, edges, score)).append('\n');
        }
        System.out.print(out);
    }
}
