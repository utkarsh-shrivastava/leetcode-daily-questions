// 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element — BRUTE FORCE (try every replacement)
// https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
// Idea: try replacing every element in turn. The best new value is always one of its neighbours
//   (copy the left one to join the run on the left, or the right one to join the run on the right).
//   After each try, scan the whole array for the longest non-decreasing run.
//   n tries, and each try scans n elements: n times n steps.
// Time: O(n^2)   Space: O(n) for the copy
import java.util.*;

class Solution {
    private int longestRun(int[] a) {
        int best = 1, cur = 1;
        for (int i = 1; i < a.length; i++) {
            cur = a[i] >= a[i - 1] ? cur + 1 : 1;
            best = Math.max(best, cur);
        }
        return best;
    }

    public int longestSubarray(int[] nums) {
        int n = nums.length;
        int best = longestRun(nums);                       // no replacement at all
        for (int i = 0; i < n; i++)                        // try replacing nums[i]
            for (int j : new int[]{i - 1, i + 1})          // ...with a neighbour's value
                if (j >= 0 && j < n) {
                    int[] a = nums.clone();
                    a[i] = nums[j];
                    best = Math.max(best, longestRun(a));  // scan the whole array again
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
            out.append(new Solution().longestSubarray(nums)).append('\n');
        }
        System.out.print(out);
    }
}
