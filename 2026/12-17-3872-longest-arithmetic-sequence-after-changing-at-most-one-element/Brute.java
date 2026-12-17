// 3872. Longest Arithmetic Sequence After Changing At Most One Element — BRUTE FORCE (try every replacement)
// https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
// Idea: try replacing every element in turn. Only three new values are worth trying: continue the step of the two
//   numbers before it, continue the step of the two numbers after it, or sit exactly halfway between its neighbours.
//   After each try, scan the whole array for the longest arithmetic stretch (same step all the way).
//   About 3n tries, and each try scans n elements: n times n steps.
// Time: O(n^2)   Space: O(n) for the copy
import java.util.*;

class Solution {
    private int longestStretch(int[] a) {
        int cur = Math.min(a.length, 2), best = cur;       // any two numbers are arithmetic
        for (int i = 2; i < a.length; i++) {
            cur = a[i] - a[i - 1] == a[i - 1] - a[i - 2] ? cur + 1 : 2;
            best = Math.max(best, cur);
        }
        return best;
    }

    public int longestArithmetic(int[] nums) {
        int n = nums.length;
        int best = longestStretch(nums);                   // no replacement at all
        for (int i = 0; i < n; i++) {                      // try replacing nums[i]
            List<Integer> values = new ArrayList<>();
            if (i >= 2) values.add(2 * nums[i - 1] - nums[i - 2]);      // continue the step from the left
            if (i + 2 < n) values.add(2 * nums[i + 1] - nums[i + 2]);   // continue the step from the right
            if (i > 0 && i < n - 1 && (nums[i + 1] - nums[i - 1]) % 2 == 0)
                values.add((nums[i - 1] + nums[i + 1]) / 2);            // halfway between the neighbours
            for (int v : values) {
                int[] a = nums.clone();
                a[i] = v;
                best = Math.max(best, longestStretch(a));  // scan the whole array again
            }
        }
        return best;
    }
}

public class Brute { // test harness: T cases of "n" + n numbers; prints the answer per case
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int n = in.nextInt();
            int[] nums = new int[n];
            for (int i = 0; i < n; i++) nums[i] = in.nextInt();
            out.append(new Solution().longestArithmetic(nums)).append('\n');
        }
        System.out.print(out);
    }
}
