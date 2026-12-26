// 3842. Toggle Light Bulbs — BRUTE FORCE (count every bulb)
// https://leetcode.com/problems/toggle-light-bulbs/
// Idea: for every bulb from 1 to 100, scan the whole list and count how many times its number shows up.
//   Every time it shows up we flip it, and it starts off, so an odd count means the bulb is on in the end.
// Time: O(100 * n)   Space: O(1) besides the answer
import java.util.*;

class Solution {
    public List<Integer> toggleLightBulbs(List<Integer> bulbs) {
        List<Integer> on = new ArrayList<>();
        for (int bulb = 1; bulb <= 100; bulb++) {      // every bulb from 1 to 100
            int count = 0;
            for (int b : bulbs) if (b == bulb) count++; // scan the whole list for it
            if (count % 2 == 1) on.add(bulb);          // flipped an odd number of times -> on
        }
        return on;                                     // already in ascending order
    }
}

public class Brute { // test harness: T, then T lines "n b1 .. bn"; prints one list per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int n = in.nextInt();
            List<Integer> bulbs = new ArrayList<>();
            for (int i = 0; i < n; i++) bulbs.add(in.nextInt());
            StringJoiner line = new StringJoiner(" ");
            for (int b : new Solution().toggleLightBulbs(bulbs)) line.add(String.valueOf(b));
            out.append(line).append('\n');
        }
        System.out.print(out);
    }
}
