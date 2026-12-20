// 2104. Sum of Subarray Ranges — BRUTE FORCE (every subarray)
// https://leetcode.com/problems/sum-of-subarray-ranges/
// Idea: try every subarray. Fix a start, stretch the end one step at a time, and keep the running largest and
//   smallest number. Each subarray adds largest minus smallest to the total.
// Time: O(n^2)   Space: O(1)
import java.util.*;

class Solution {
    public long subArrayRanges(int[] nums) {
        long total = 0;
        for (int i = 0; i < nums.length; i++) {           // every start
            int big = nums[i], small = nums[i];
            for (int j = i; j < nums.length; j++) {       // stretch the end
                big = Math.max(big, nums[j]);
                small = Math.min(small, nums[j]);
                total += (long) big - small;              // this subarray's range
            }
        }
        return total;
    }
}

public class Brute { // test harness: T cases of "n" + n numbers; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int n = in.nextInt();
            int[] nums = new int[n];
            for (int i = 0; i < n; i++) nums[i] = in.nextInt();
            out.append(new Solution().subArrayRanges(nums)).append('\n');
        }
        System.out.print(out);
    }
}
