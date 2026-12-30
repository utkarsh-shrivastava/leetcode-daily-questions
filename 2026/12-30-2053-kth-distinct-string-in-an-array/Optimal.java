// 2053. Kth Distinct String in an Array — OPTIMAL (Hash Map)
// https://leetcode.com/problems/kth-distinct-string-in-an-array/
// Idea: pass 1 counts every string in a hash map. Pass 2 walks the list again, in the original order: every string
//   with a count of one takes one off k, and when k hits zero, that string is the answer.
// Time: O(n) (two passes; strings are at most 5 letters, so hashing one is O(1))   Space: O(n)
import java.util.*;

class Solution {
    public String kthDistinct(String[] arr, int k) {
        Map<String, Integer> count = new HashMap<>();
        for (String s : arr) count.merge(s, 1, Integer::sum); // pass 1: count every string
        for (String s : arr) {                         // pass 2: same list, original order
            if (count.get(s) == 1 && --k == 0) return s; // distinct -> take one off k; zero -> the answer
        }
        return "";                                     // fewer than k distinct strings
    }
}

public class Optimal { // test harness: T, then T lines "k s1 .. sn"; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = Integer.parseInt(in.nextLine().trim());
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            String[] parts = in.nextLine().trim().split(" ");
            String[] arr = Arrays.copyOfRange(parts, 1, parts.length);
            out.append(new Solution().kthDistinct(arr, Integer.parseInt(parts[0]))).append('\n');
        }
        System.out.print(out);
    }
}
