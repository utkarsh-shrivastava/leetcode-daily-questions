// 1961. Check If String Is a Prefix of Array — OPTIMAL (two pointers)
// https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
// Idea: one pointer walks along s, the other walks through the words. Every letter of the next word must match
//   the letter under the s pointer. If s runs out in the middle of a word, or a letter differs, the answer is false.
//   If s runs out exactly at the end of a word, the answer is true.
// Time: O(len(s)) (we stop as soon as s is used up)   Space: O(1)
import java.util.*;

class Solution {
    public boolean isPrefixString(String s, String[] words) {
        int i = 0;                                         // pointer into s
        for (String w : words) {                           // pointer through the words
            for (int j = 0; j < w.length(); j++) {
                if (i == s.length() || s.charAt(i) != w.charAt(j)) return false; // ran out mid-word, or a letter differs
                i++;
            }
            if (i == s.length()) return true;              // s ended exactly at a word boundary
        }
        return false;                                      // used every word and s still has letters left
    }
}

public class Optimal { // test harness: T cases of "s n" + n words; prints true/false per case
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
