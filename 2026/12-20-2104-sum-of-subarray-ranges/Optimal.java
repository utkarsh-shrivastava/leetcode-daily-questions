// 2104. Sum of Subarray Ranges — OPTIMAL (monotonic stack, contribution of each number)
// https://leetcode.com/problems/sum-of-subarray-ranges/
// Idea: the sum of all ranges = (sum of every subarray's largest) - (sum of every subarray's smallest).
//   Flip the question: in how many subarrays is nums[i] the largest? Find how far it reaches left and right
//   before a bigger number blocks it; that is left x right subarrays, so it adds nums[i] x left x right.
//   A monotonic stack finds those walls for every number in one pass. Do the same for the smallest and subtract.
//   Ties: a number stops at a bigger one on its left, but at a bigger-or-equal one on its right, so a subarray
//   with two equal largest numbers is counted only once.
// Time: O(n)   Space: O(n)
import java.util.*;

class Solution {
    public long subArrayRanges(int[] nums) {
        return sumOf(nums, true) - sumOf(nums, false);
    }

    // sum over all subarrays of their largest (largest = true) or smallest (largest = false)
    private long sumOf(int[] nums, boolean largest) {
        int n = nums.length;
        long total = 0;
        int[] stack = new int[n];                          // indexes, each one 'beaten' by the one below it
        int top = 0;
        for (int j = 0; j <= n; j++) {                     // j == n is a sentinel that empties the stack
            while (top > 0 && (j == n || !beats(nums[stack[top - 1]], nums[j], largest))) {
                int i = stack[--top];                      // nums[j] is the right wall for nums[i]
                long left = i - (top > 0 ? stack[top - 1] : -1); // the new top is the left wall
                long right = j - i;
                total += nums[i] * left * right;           // nums[i] wins left x right subarrays
            }
            if (j < n) stack[top++] = j;
        }
        return total;
    }

    private boolean beats(int a, int b, boolean largest) {
        return largest ? a > b : a < b;
    }
}

public class Optimal { // test harness: T cases of "n" + n numbers; prints one answer per line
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
