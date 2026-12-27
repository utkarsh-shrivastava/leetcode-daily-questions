// 3894. Traffic Signal Color — BRUTE FORCE (compare with every second)
// https://leetcode.com/problems/traffic-signal-color/
// Idea: write down every second that has a color (0, 30, then 31 all the way to 90) and compare the timer
//   with them one by one. If none of them match, the timer is invalid.
// Time: O(k) for the k = 62 seconds that have a color   Space: O(k)
import java.util.*;

class Solution {
    public String trafficSignal(int timer) {
        List<Integer> seconds = new ArrayList<>(List.of(0, 30));
        List<String> colors = new ArrayList<>(List.of("Green", "Orange"));
        for (int second = 31; second <= 90; second++) { // every red second: 31, 32, ..., 90
            seconds.add(second);
            colors.add("Red");
        }
        for (int i = 0; i < seconds.size(); i++) {      // compare them one by one
            if (timer == seconds.get(i)) return colors.get(i);
        }
        return "Invalid";                               // matched nothing
    }
}

public class Brute { // test harness: T, then T timers; prints one color per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) out.append(new Solution().trafficSignal(in.nextInt())).append('\n');
        System.out.print(out);
    }
}
