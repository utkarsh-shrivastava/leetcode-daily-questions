// 3842. Toggle Light Bulbs — OPTIMAL (Hash Set)
// https://leetcode.com/problems/toggle-light-bulbs/
// Idea: keep a set that holds only the bulbs that are on. Walk the list once: if the number is already in the set,
//   the bulb is on, so remove it; if it's not, add it. Then sort what's left in the set.
// Time: O(n log n) (one pass with O(1) average set operations, plus the sort)   Space: O(n)
import java.util.*;

class Solution {
    public List<Integer> toggleLightBulbs(List<Integer> bulbs) {
        Set<Integer> on = new HashSet<>();             // only the bulbs that are on; all start off
        for (int b : bulbs) {                          // one pass over the list
            if (on.contains(b)) on.remove(b);          // it's on -> switch it off
            else on.add(b);                            // it's off -> switch it on
        }
        List<Integer> ans = new ArrayList<>(on);
        Collections.sort(ans);                         // ascending order
        return ans;
    }
}

public class Optimal { // test harness: T, then T lines "n b1 .. bn"; prints one list per line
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
