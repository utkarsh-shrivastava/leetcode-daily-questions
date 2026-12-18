// 3500. Minimum Cost to Divide Array Into Subarrays — OPTIMAL (dynamic programming on suffixes)
// https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
// Idea: the "k times the order" part is the trick. Every new cut adds k times all the cost to its right,
//   so a piece starting at i pays k * (cost from i to the end) and no longer needs to know its order.
//   Now dp[i] = cheapest way to divide the suffix starting at i:
//   dp[i] = min over the piece's end j of  prefixNums[j] * cost(i..j) + k * cost(i..end) + dp[j+1].
// Time: O(n^2)   Space: O(n)
import java.util.*;

class Solution {
    public long minimumCost(int[] nums, int[] cost, int k) {
        int n = nums.length;
        long[] pn = new long[n + 1], pc = new long[n + 1];  // prefix sums of nums and cost
        for (int i = 0; i < n; i++) {
            pn[i + 1] = pn[i] + nums[i];
            pc[i + 1] = pc[i] + cost[i];
        }
        long[] dp = new long[n + 1];                       // dp[n] = 0: nothing left to divide
        for (int i = n - 1; i >= 0; i--) {                 // the next piece starts at i
            long extra = (long) k * (pc[n] - pc[i]);       // k times every cost from i to the end
            long best = Long.MAX_VALUE;
            for (int j = i; j < n; j++)                    // ... and ends at j
                best = Math.min(best, pn[j + 1] * (pc[j + 1] - pc[i]) + extra + dp[j + 1]);
            dp[i] = best;
        }
        return dp[0];
    }
}

public class Optimal { // test harness: T cases of "n k" + nums + cost; prints the answer per case
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int n = in.nextInt(), k = in.nextInt();
            int[] nums = new int[n], cost = new int[n];
            for (int i = 0; i < n; i++) nums[i] = in.nextInt();
            for (int i = 0; i < n; i++) cost[i] = in.nextInt();
            out.append(new Solution().minimumCost(nums, cost, k)).append('\n');
        }
        System.out.print(out);
    }
}
