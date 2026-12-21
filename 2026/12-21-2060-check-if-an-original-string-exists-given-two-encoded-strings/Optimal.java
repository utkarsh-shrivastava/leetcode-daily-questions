// 2060. Check if an Original String Exists Given Two Encoded Strings — OPTIMAL (dynamic programming on the gap)
// https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
// Idea: keep a pointer on each string and one number, the gap: how many hidden letters (blanks) s1 is ahead of s2.
//   Negative means s2 is ahead. Whoever is behind moves next: a letter fills one blank, a number (1, 2 or 3 digits)
//   jumps that far. When the gap is zero, a number may move ahead, but two letters must match.
//   Both strings finished with gap zero = true.
//   Remember every (i, j, gap) already tried, so no spot is solved twice.
// A group has at most 3 digits, so the gap always stays between -999 and 999.
// Time: O(n * m * 1000)   Space: O(n * m * 1000)
import java.util.*;

class Solution {
    private static final int OFFSET = 1000;                // the gap can be negative, so shift it
    private String s1, s2;
    private boolean[][][] failed;                          // spots already tried that lead nowhere

    public boolean possiblyEquals(String s1, String s2) {
        this.s1 = s1;
        this.s2 = s2;
        failed = new boolean[s1.length() + 1][s2.length() + 1][2 * OFFSET];
        return solve(0, 0, 0);
    }

    private boolean solve(int i, int j, int gap) {
        if (i == s1.length() && j == s2.length()) return gap == 0; // both finished and level
        if (failed[i][j][gap + OFFSET]) return false;      // same pointers, same gap: already solved
        boolean ok = tryMoves(i, j, gap);
        if (!ok) failed[i][j][gap + OFFSET] = true;
        return ok;
    }

    private boolean tryMoves(int i, int j, int gap) {
        int n = s1.length(), m = s2.length();
        if (gap <= 0 && i < n && Character.isDigit(s1.charAt(i))) { // s1 is not ahead: reads a number: try 1, 2 or 3 digits
            int num = 0;
            for (int k = i; k < n && Character.isDigit(s1.charAt(k)); k++) {
                num = num * 10 + (s1.charAt(k) - '0');
                if (solve(k + 1, j, gap + num)) return true;
            }
            return false;
        }
        if (gap >= 0 && j < m && Character.isDigit(s2.charAt(j))) { // s2 is not ahead: reads a number: try 1, 2 or 3 digits
            int num = 0;
            for (int k = j; k < m && Character.isDigit(s2.charAt(k)); k++) {
                num = num * 10 + (s2.charAt(k) - '0');
                if (solve(i, k + 1, gap - num)) return true;
            }
            return false;
        }
        if (gap > 0) return j < m && solve(i, j + 1, gap - 1); // s1 is ahead: s2's letter fills a blank
        if (gap < 0) return i < n && solve(i + 1, j, gap + 1); // s2 is ahead: s1's letter fills a blank
        // level: nothing is hidden, so the two letters must match
        return i < n && j < m && s1.charAt(i) == s2.charAt(j) && solve(i + 1, j + 1, 0);
    }
}

public class Optimal { // test harness: T, then T lines of "s1 s2"; prints true/false per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) out.append(new Solution().possiblyEquals(in.next(), in.next())).append('\n');
        System.out.print(out);
    }
}
