// 1796. Second Largest Digit in a String — BRUTE FORCE (sort every digit)
// https://leetcode.com/problems/second-largest-digit-in-a-string/
// Idea: pull out every digit, sort them from biggest to smallest, then walk down until the value changes.
//   The first value that isn't the biggest is the answer. If it never changes, return -1.
// Time: O(n log n) (sorting up to n digits)   Space: O(n)
import java.util.*;

class Solution {
    public int secondHighest(String s) {
        List<Integer> digits = new ArrayList<>();
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) digits.add(c - '0');  // pull out every digit
        }
        digits.sort(Collections.reverseOrder());            // biggest to smallest
        for (int d : digits) {                              // walk down until the value changes
            if (d != digits.get(0)) return d;               // first value below the biggest
        }
        return -1;                                          // no digits, or only one distinct digit
    }
}

public class Brute { // test harness: T, then T strings (one per line); prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = Integer.parseInt(in.nextLine().trim());
        StringBuilder out = new StringBuilder();
        while (t-- > 0) out.append(new Solution().secondHighest(in.nextLine().trim())).append('\n');
        System.out.print(out);
    }
}
