// 2060. Check if an Original String Exists Given Two Encoded Strings — BRUTE FORCE (every reading of both strings)
// https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
// Idea: write out every way to read s1 and every way to read s2. A number becomes that many blanks ('?'), a letter
//   stays a letter. Then compare every pair: same length, and wherever both have a letter, the letters match.
// Time: O(R1 * R2 * L), where R = readings of a string (a 3-digit group has 4, so up to 4^10, about a million)
//   and L = the length of a reading.   Space: O((R1 + R2) * L)
import java.util.*;

class Solution {
    public boolean possiblyEquals(String s1, String s2) {
        List<String> first = readings(s1), second = readings(s2);
        for (String a : first)
            for (String b : second)
                if (match(a, b)) return true;              // compare every pair
        return false;
    }

    // every way to read s, with '?' for each hidden letter
    private List<String> readings(String s) {
        List<String> out = new ArrayList<>();
        if (s.isEmpty()) {
            out.add("");
            return out;
        }
        if (Character.isLetter(s.charAt(0))) {
            for (String rest : readings(s.substring(1))) out.add(s.charAt(0) + rest);
            return out;
        }
        int num = 0;
        for (int k = 0; k < s.length() && Character.isDigit(s.charAt(k)); k++) { // read 1 digit, 2 digits, 3 digits...
            num = num * 10 + (s.charAt(k) - '0');
            String blanks = "?".repeat(num);
            for (String rest : readings(s.substring(k + 1))) out.add(blanks + rest);
        }
        return out;
    }

    private boolean match(String a, String b) {
        if (a.length() != b.length()) return false;
        for (int i = 0; i < a.length(); i++) {
            char x = a.charAt(i), y = b.charAt(i);
            if (x != y && x != '?' && y != '?') return false;
        }
        return true;
    }
}

public class Brute { // test harness: T, then T lines of "s1 s2"; prints true/false per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) out.append(new Solution().possiblyEquals(in.next(), in.next())).append('\n');
        System.out.print(out);
    }
}
