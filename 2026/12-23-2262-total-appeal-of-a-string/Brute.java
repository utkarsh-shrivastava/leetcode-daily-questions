// 2262. Total Appeal of A String — BRUTE FORCE (every substring, grow a set of letters)
// https://leetcode.com/problems/total-appeal-of-a-string/
// Idea: pick every start, then extend the substring one letter at a time, keeping a set of the letters seen.
//   The appeal of each substring is the size of that set, so add it to the total.
// Time: O(n^2)   Space: O(1)  (the set holds at most 26 letters)
import java.util.*;

class Solution {
    public long appealSum(String s) {
        long total = 0;
        int n = s.length();
        for (int i = 0; i < n; i++) {                 // every start
            boolean[] seen = new boolean[26];
            int distinct = 0;
            for (int j = i; j < n; j++) {             // extend the substring s[i..j]
                int c = s.charAt(j) - 'a';
                if (!seen[c]) { seen[c] = true; distinct++; }
                total += distinct;                    // appeal = number of distinct letters
            }
        }
        return total;
    }
}

public class Brute { // test harness: T cases, one string per line; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) out.append(new Solution().appealSum(in.next())).append('\n');
        System.out.print(out);
    }
}
