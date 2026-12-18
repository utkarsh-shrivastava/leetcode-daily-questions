// 3500. Minimum Cost to Divide Array Into Subarrays — BRUTE FORCE (try every way to cut)
// https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
// Idea: between every two neighbours we either cut or we don't, so there are 2^(n-1) ways to divide the array.
//   Try every one, price each piece straight from the formula (prefix of nums up to its end, plus k times its
//   order, times the sum of its costs) and keep the cheapest total.
// Time: O(2^n * n)   Space: O(1)
import java.util.*;

class Solution {
    public long minimumCost(int[] nums, int[] cost, int k) {
        int n = nums.length;
        long best = Long.MAX_VALUE;
        for (long mask = 0; mask < (1L << (n - 1)); mask++) {  // bit j set = cut after index j
            long total = 0, prefix = 0, pieceCost = 0;
            int order = 1;
            for (int r = 0; r < n; r++) {
                prefix += nums[r];                         // nums[0] + ... + nums[r]
                pieceCost += cost[r];
                if (r == n - 1 || ((mask >> r) & 1) == 1) { // a piece ends at r
                    total += (prefix + (long) k * order) * pieceCost;
                    order++;
                    pieceCost = 0;
                }
            }
            best = Math.min(best, total);
        }
        return best;
    }
}

public class Brute { // test harness: T cases of "n k" + nums + cost; prints the answer per case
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
