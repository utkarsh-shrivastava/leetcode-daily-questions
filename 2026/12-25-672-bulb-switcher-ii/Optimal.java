// 672. Bulb Switcher II — OPTIMAL (Bit Manipulation: 16 button combos)
// https://leetcode.com/problems/bulb-switcher-ii/
// Idea: pressing a button twice undoes it, and the order of presses doesn't matter. So all that counts is whether
//   each button was pressed an odd number of times: four bits, sixteen combos. A combo that uses k buttons is
//   possible when k <= presses and k has the same parity as presses (the extra presses cancel in pairs).
//   Every button's pattern repeats every six bulbs, so only the first min(n, 6) bulbs matter. Apply each possible
//   combo and put the status in a set (some combos give the same status, e.g. buttons 2 + 3 = button 1).
// Time: O(1) (16 combos x 6 bulbs)   Space: O(1)
import java.util.*;

class Solution {
    public int flipLights(int n, int presses) {
        int m = Math.min(n, 6);                        // the pattern repeats every 6 bulbs
        Set<Integer> statuses = new HashSet<>();
        for (int mask = 0; mask < 16; mask++) {        // bit b set = button b+1 pressed an odd number of times
            int used = Integer.bitCount(mask);
            if (used > presses || (presses - used) % 2 == 1) continue; // not possible with exactly `presses`
            int status = 0;                            // bit j set = bulb j+1 is off
            for (int j = 0; j < m; j++) {
                int label = j + 1, flips = 0;
                if ((mask & 1) != 0) flips++;                          // button 1: all
                if ((mask & 2) != 0 && label % 2 == 0) flips++;        // button 2: even
                if ((mask & 4) != 0 && label % 2 == 1) flips++;        // button 3: odd
                if ((mask & 8) != 0 && label % 3 == 1) flips++;        // button 4: 1, 4, 7, ...
                if (flips % 2 == 1) status |= 1 << j;
            }
            statuses.add(status);
        }
        return statuses.size();
    }
}

public class Optimal { // test harness: T cases "n presses"; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int n = in.nextInt(), p = in.nextInt();
            out.append(new Solution().flipLights(n, p)).append('\n');
        }
        System.out.print(out);
    }
}
