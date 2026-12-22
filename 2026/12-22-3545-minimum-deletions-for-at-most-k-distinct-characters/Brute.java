// 3545. Minimum Deletions for At Most K Distinct Characters — BRUTE FORCE (try every set of letters to keep)
// https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
// Idea: try every group of distinct letters we could keep. If the group has at most k letters, every other
//   letter must be deleted, so count those deletions and keep the smallest answer.
// Time: O(2^d * n) with d distinct letters   Space: O(d)
import java.util.*;

class Solution {
    public int minDeletion(String s, int k) {
        TreeSet<Character> set = new TreeSet<>();
        for (char c : s.toCharArray()) set.add(c);
        List<Character> letters = new ArrayList<>(set);
        int d = letters.size();
        int best = s.length();
        for (int mask = 0; mask < (1 << d); mask++) {            // every group of letters to keep
            if (Integer.bitCount(mask) > k) continue;            // too many distinct letters left
            boolean[] keep = new boolean[26];
            for (int i = 0; i < d; i++)
                if ((mask >> i & 1) == 1) keep[letters.get(i) - 'a'] = true;
            int deleted = 0;
            for (char c : s.toCharArray()) if (!keep[c - 'a']) deleted++;   // delete everything not kept
            best = Math.min(best, deleted);
        }
        return best;
    }
}

public class Brute { // test harness: T cases of "s k"; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            String s = in.next();
            int k = in.nextInt();
            out.append(new Solution().minDeletion(s, k)).append('\n');
        }
        System.out.print(out);
    }
}
