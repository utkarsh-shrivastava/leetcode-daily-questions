// 3964. Minimum Lights to Illuminate a Road — OPTIMAL (Difference Array)
// https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
// Idea: write two marks per bulb, +1 where its light starts and -1 right after it ends. The running total is
//   how many bulbs light each spot, so zero means dark. At a dark spot i, the new bulb goes one step to the
//   right (it covers i, i+1, i+2), then we jump past those three.
// Time: O(n)   Space: O(n)
import java.util.*;

class Solution {
    public int minLights(int[] lights) {
        int n = lights.length;
        int[] marks = new int[n + 1];
        for (int i = 0; i < n; i++) {
            if (lights[i] == 0) continue;
            marks[Math.max(0, i - lights[i])]++;                // the light starts here
            marks[Math.min(n - 1, i + lights[i]) + 1]--;        // and has ended here
        }
        int[] total = new int[n];                               // total[i] = how many bulbs light spot i
        int running = 0;
        for (int i = 0; i < n; i++) {
            running += marks[i];
            total[i] = running;
        }
        int bulbs = 0, i = 0;
        while (i < n) {
            if (total[i] == 0) {    // dark: new bulb one step to the right
                bulbs++;
                i += 3;             // jump past the three spots it covers
            } else {
                i++;
            }
        }
        return bulbs;
    }
}

public class Optimal { // test harness: T cases of "n" + n numbers; prints one answer per line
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
