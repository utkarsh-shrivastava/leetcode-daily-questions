// 3545. Minimum Deletions for At Most K Distinct Characters — OPTIMAL (Greedy: count, sort, drop the rarest)
// https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
// Idea: count every letter. If there are d distinct letters and d > k, we must wipe out d - k of them.
//   Wiping a letter costs its count, so greedily wipe the rarest ones: sort the counts and add the smallest d - k.
// Time: O(n + d log d)   Space: O(d)  (d <= 26)
import java.util.*;

class Solution {
    public int minDeletion(String s, int k) {
        int[] freq = new int[26];
        for (char c : s.toCharArray()) freq[c - 'a']++;          // count every letter
        List<Integer> counts = new ArrayList<>();
        for (int f : freq) if (f > 0) counts.add(f);
        Collections.sort(counts);                                // rarest first
        int extra = counts.size() - k;                           // how many letters must go
        int deleted = 0;
        for (int i = 0; i < extra; i++) deleted += counts.get(i); // wipe out the rarest ones
        return deleted;
    }
}

public class Optimal { // test harness: T cases of "s k"; prints one answer per line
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
