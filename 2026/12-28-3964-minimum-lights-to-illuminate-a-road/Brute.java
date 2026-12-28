// 3964. Minimum Lights to Illuminate a Road — BRUTE FORCE (paint every spot)
// https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
// Idea: take every bulb and walk over every spot it reaches, marking each one as lit.
//   Then go through the dark spots from left to right and count the new bulbs.
// Time: O(n^2) (one bulb can light the whole road)   Space: O(n)
import java.util.*;

class Solution {
    public int minLights(int[] lights) {
        int n = lights.length;
        boolean[] lit = new boolean[n];
        for (int i = 0; i < n; i++) {
            if (lights[i] == 0) continue;
            int from = Math.max(0, i - lights[i]), to = Math.min(n - 1, i + lights[i]);
            for (int j = from; j <= to; j++) lit[j] = true;     // every spot this bulb reaches
        }
        int bulbs = 0, i = 0;
        while (i < n) {
            if (lit[i]) {
                i++;
            } else {            // dark: a new bulb at i + 1 covers i, i + 1 and i + 2
                bulbs++;
                i += 3;
            }
        }
        return bulbs;
    }
}

public class Brute { // test harness: T cases of "n" + n numbers; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int[] lights = new int[in.nextInt()];
            for (int i = 0; i < lights.length; i++) lights[i] = in.nextInt();
            out.append(new Solution().minLights(lights)).append('\n');
        }
        System.out.print(out);
    }
}
