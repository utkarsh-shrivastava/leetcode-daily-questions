// 3530. Maximum Profit from Valid Topological Order in DAG — OPTIMAL (bitmask dynamic programming)
// https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
// Idea: we don't care in which order the nodes were placed, only WHICH nodes are placed. So one bitmask (one
//   yes/no bit per node) is the whole state, and dp[mask] = best profit after placing exactly those nodes.
//   The next position is simply (number of placed nodes) + 1.
// Time: O(2^n * n)   Space: O(2^n)
import java.util.*;

class Solution {
    public int maxProfit(int n, int[][] edges, int[] score) {
        int[] need = new int[n];                           // need[v] = bits of the nodes that must come before v
        for (int[] e : edges) need[e[1]] |= 1 << e[0];

        int full = (1 << n) - 1;
        int[] dp = new int[full + 1];                      // dp[mask] = best profit with exactly these nodes placed
        Arrays.fill(dp, -1);
        dp[0] = 0;                                         // nothing placed yet
        for (int mask = 0; mask < full; mask++) {
            if (dp[mask] < 0) continue;                    // no valid order places exactly these nodes
            int position = Integer.bitCount(mask) + 1;     // placed nodes + 1
            for (int v = 0; v < n; v++) {
                boolean isPlaced = ((mask >> v) & 1) == 1;
                if (isPlaced || (need[v] & mask) != need[v]) continue;
                int next = mask | (1 << v);                // turn on v's bit
                dp[next] = Math.max(dp[next], dp[mask] + score[v] * position);
            }
        }
        return dp[full];
    }
}

public class Optimal { // test harness: T cases of "n m" + score + m edges; prints the answer per case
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
