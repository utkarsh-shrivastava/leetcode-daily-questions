// 3872. Longest Arithmetic Sequence After Changing At Most One Element — OPTIMAL (prefix & suffix arrays)
// https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
// Idea: left[i] = length of the arithmetic stretch that ENDS at i, right[i] = the stretch that STARTS at i.
//   Replacing nums[i] always extends one side by one. And if the gap between its two neighbours is even, half the gap
//   is the step: the new number joins both neighbours, plus the whole stretch on each side that has that same step.
// Time: O(n)   Space: O(n)
import java.util.*;

class Solution {
    public int longestArithmetic(int[] nums) {
        int n = nums.length;
        if (n <= 2) return n;
        int[] left = new int[n], right = new int[n];
        Arrays.fill(left, 2);                              // any two numbers are arithmetic
        Arrays.fill(right, 2);
        left[0] = right[n - 1] = 1;
        for (int i = 2; i < n; i++)                        // stretch ending at i
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) left[i] = left[i - 1] + 1;
        for (int i = n - 3; i >= 0; i--)                   // stretch starting at i
            if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]) right[i] = right[i + 1] + 1;
        int best = 0;
        for (int i = 0; i < n; i++) {                      // replace nums[i]
            if (i > 0) best = Math.max(best, left[i - 1] + 1);          // extend the stretch on the left
            if (i < n - 1) best = Math.max(best, right[i + 1] + 1);     // extend the stretch on the right
            if (i > 0 && i < n - 1 && (nums[i + 1] - nums[i - 1]) % 2 == 0) {
                int step = (nums[i + 1] - nums[i - 1]) / 2;  // the gap splits into two equal steps
                int total = 3;                               // left neighbour + new number + right neighbour
                if (i >= 2 && nums[i - 1] - nums[i - 2] == step)
                    total += left[i - 1] - 1;                // the left stretch has the same step: join it
                if (i + 2 < n && nums[i + 2] - nums[i + 1] == step)
                    total += right[i + 1] - 1;               // the right stretch has the same step: join it
                best = Math.max(best, total);
            }
        }
        return best;  // (replacing a number never hurts, so this covers "no change")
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
            out.append(new Solution().longestArithmetic(nums)).append('\n');
        }
        System.out.print(out);
    }
}
