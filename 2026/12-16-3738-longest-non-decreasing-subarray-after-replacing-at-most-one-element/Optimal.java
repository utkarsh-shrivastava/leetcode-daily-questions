// 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element — OPTIMAL (prefix & suffix arrays)
// https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
// Idea: left[i] = length of the non-decreasing run that ENDS at i, right[i] = the run that STARTS at i.
//   Replacing nums[i] can glue the run ending at i-1 to the run starting at i+1, if nums[i-1] <= nums[i+1]:
//   that gives left[i-1] + 1 + right[i+1]. If they can't be glued, it still extends one side by one.
// Time: O(n)   Space: O(n)
import java.util.*;

class Solution {
    public int longestSubarray(int[] nums) {
        int n = nums.length;
        int[] left = new int[n], right = new int[n];
        Arrays.fill(left, 1);
        Arrays.fill(right, 1);
        for (int i = 1; i < n; i++)                        // run ending at i
            if (nums[i] >= nums[i - 1]) left[i] = left[i - 1] + 1;
        for (int i = n - 2; i >= 0; i--)                   // run starting at i
            if (nums[i] <= nums[i + 1]) right[i] = right[i + 1] + 1;
        int best = 0;
        for (int x : left) best = Math.max(best, x);       // no replacement
        for (int i = 0; i < n; i++) {                      // replace nums[i]
            if (i > 0) best = Math.max(best, left[i - 1] + 1);          // extend the run on the left
            if (i < n - 1) best = Math.max(best, right[i + 1] + 1);     // extend the run on the right
            if (i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1])
                best = Math.max(best, left[i - 1] + 1 + right[i + 1]);  // glue both runs together
        }
        return best;
    }
}

public class Optimal { // test harness: T cases of "n" + n numbers; prints the answer per case
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int n = in.nextInt();
            int[] nums = new int[n];
            for (int i = 0; i < n; i++) nums[i] = in.nextInt();
            out.append(new Solution().longestSubarray(nums)).append('\n');
        }
        System.out.print(out);
    }
}
