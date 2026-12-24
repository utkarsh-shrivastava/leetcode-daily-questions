// 319. Bulb Switcher — OPTIMAL (Math: count the perfect squares)
// https://leetcode.com/problems/bulb-switcher/
// Idea: bulb k is flipped once for every divisor of k. Divisors come in pairs (2 x 6 = 12), so the count is
//   even and the bulb ends off... unless k is a perfect square (4 x 4 = 16 pairs with itself), giving an odd count.
//   So only the perfect squares stay on, and there are floor(sqrt(n)) of them up to n.
// Time: O(1)   Space: O(1)
import java.util.*;

class Solution {
    public int bulbSwitch(int n) {
        long r = (long) Math.sqrt(n);                  // floor of the square root...
        while (r * r > n) r--;                         // ...corrected for floating-point error
        while ((r + 1) * (r + 1) <= n) r++;
        return (int) r;                                // the perfect squares 1, 4, 9, ... up to n
    }
}

public class Optimal { // test harness: T values of n; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) out.append(new Solution().bulbSwitch(in.nextInt())).append('\n');
        System.out.print(out);
    }
}
