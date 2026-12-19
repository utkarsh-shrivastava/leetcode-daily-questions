// 1961. Check If String Is a Prefix of Array — BRUTE FORCE (build every prefix string)
// https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
// Idea: there are only n prefix strings: words[0], words[0]+words[1], and so on.
//   Build each one from scratch by gluing the first k words together, and check if it equals s.
// Time: O(n * L) where L is the total length of the words (each prefix is rebuilt)   Space: O(L)
import java.util.*;

class Solution {
    public boolean isPrefixString(String s, String[] words) {
        for (int k = 1; k <= words.length; k++) {
            StringBuilder prefix = new StringBuilder();
            for (int j = 0; j < k; j++) prefix.append(words[j]);  // glue the first k words together again
            if (prefix.toString().equals(s)) return true;          // one of the prefix strings is exactly s
        }
        return false;
    }
}

public class Brute { // test harness: T cases of "s n" + n words; prints true/false per case
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            String s = in.next();
            int n = in.nextInt();
            String[] words = new String[n];
            for (int i = 0; i < n; i++) words[i] = in.next();
            out.append(new Solution().isPrefixString(s, words)).append('\n');
        }
        System.out.print(out);
    }
}
