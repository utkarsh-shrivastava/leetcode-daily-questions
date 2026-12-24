// 319. Bulb Switcher — BRUTE FORCE (simulate every round)
// https://leetcode.com/problems/bulb-switcher/
// Idea: line up n bulbs, all off. In round i, flip every i-th bulb. After n rounds, count the bulbs that are on.
// Time: O(n log n) flips (n/1 + n/2 + ... + n/n)   Space: O(n)
import java.util.*;

class Solution {
    public int bulbSwitch(int n) {
        boolean[] on = new boolean[n + 1];             // bulbs 1..n, all off
        for (int i = 1; i <= n; i++)                   // round i
            for (int bulb = i; bulb <= n; bulb += i)   // flip every i-th bulb
                on[bulb] = !on[bulb];
        int count = 0;
        for (int b = 1; b <= n; b++) if (on[b]) count++; // how many are still on
        return count;
    }
}

public class Brute { // test harness: T values of n; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) out.append(new Solution().bulbSwitch(in.nextInt())).append('\n');
        System.out.print(out);
    }
}
