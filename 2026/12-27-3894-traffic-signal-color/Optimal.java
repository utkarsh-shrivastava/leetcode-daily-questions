// 3894. Traffic Signal Color — OPTIMAL (Range Check)
// https://leetcode.com/problems/traffic-signal-color/
// Idea: the red seconds sit side by side with no gaps, so only the two edges matter. Check the exact matches
//   (0 and 30), then check if the timer is above 30 and at most 90. Anything else is invalid.
// Time: O(1) (at most four comparisons)   Space: O(1)
import java.util.*;

class Solution {
    public String trafficSignal(int timer) {
        if (timer == 0) return "Green";                 // exact match
        if (timer == 30) return "Orange";               // exact match, so 30 itself is not red
        if (timer > 30 && timer <= 90) return "Red";    // inside the range; 90 is included
        return "Invalid";                               // fell through every rule
    }
}

public class Optimal { // test harness: T, then T timers; prints one color per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) out.append(new Solution().trafficSignal(in.nextInt())).append('\n');
        System.out.print(out);
    }
}
