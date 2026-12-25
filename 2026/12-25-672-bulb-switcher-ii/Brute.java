// 672. Bulb Switcher II — BRUTE FORCE (try every sequence of presses)
// https://leetcode.com/problems/bulb-switcher-ii/
// Idea: all n bulbs start on. For each of the `presses` presses, try all four buttons, so we walk through every
//   sequence of presses (4 to the power of presses of them), simulate each one, and count the different statuses.
// Time: O(4^presses * presses * n)   Space: O(4^presses * n) in the worst case for the set
import java.util.*;

class Solution {
    private int n;
    private Set<String> seen;

    public int flipLights(int n, int presses) {
        this.n = n;
        seen = new HashSet<>();
        boolean[] bulbs = new boolean[n];
        Arrays.fill(bulbs, true);                      // all bulbs start on
        go(bulbs, presses);
        return seen.size();
    }

    private void go(boolean[] bulbs, int left) {       // try every button for every press left
        if (left == 0) {
            seen.add(Arrays.toString(bulbs));          // one finished sequence -> one status
            return;
        }
        for (int button = 1; button <= 4; button++) go(press(bulbs, button), left - 1);
    }

    private boolean[] press(boolean[] bulbs, int button) {
        boolean[] out = bulbs.clone();
        for (int j = 0; j < n; j++) {
            int label = j + 1;
            if (button == 1 || (button == 2 && label % 2 == 0) || (button == 3 && label % 2 == 1)
                    || (button == 4 && label % 3 == 1)) out[j] = !out[j];
        }
        return out;
    }
}

public class Brute { // test harness: T cases "n presses"; prints one answer per line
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
