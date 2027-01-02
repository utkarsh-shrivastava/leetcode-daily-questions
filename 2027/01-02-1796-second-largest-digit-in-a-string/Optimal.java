// 1796. Second Largest Digit in a String — OPTIMAL (Running Maximum, top two)
// https://leetcode.com/problems/second-largest-digit-in-a-string/
// Idea: walk the string once and remember only two digits: the largest and the second largest so far.
//   A bigger digit takes first place and the old largest drops to second. A digit in between takes second place.
//   A digit equal to the largest changes nothing, so copies never count twice.
// Time: O(n) (one pass)   Space: O(1)
import java.util.*;

class Solution {
    public int secondHighest(String s) {
        int largest = -1, second = -1;             // both places start empty
        for (char c : s.toCharArray()) {
            if (!Character.isDigit(c)) continue;  // letters are skipped
            int d = c - '0';
            if (d > largest) {                     // new largest: the old one drops to second
                second = largest;
                largest = d;
            } else if (d < largest && d > second) { // in between: takes second place
                second = d;
            }
        }
        return second;                             // still -1 if nobody took second place
    }
}

public class Optimal { // test harness: T, then T strings (one per line); prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = Integer.parseInt(in.nextLine().trim());
        StringBuilder out = new StringBuilder();
        while (t-- > 0) out.append(new Solution().secondHighest(in.nextLine().trim())).append('\n');
        System.out.print(out);
    }
}
