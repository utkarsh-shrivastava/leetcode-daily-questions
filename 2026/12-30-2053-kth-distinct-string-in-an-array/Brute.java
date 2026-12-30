// 2053. Kth Distinct String in an Array — BRUTE FORCE (count every string from scratch)
// https://leetcode.com/problems/kth-distinct-string-in-an-array/
// Idea: go through the list, and for each string scan the whole list again to count how many times it shows up.
//   A count of one means it's distinct. The k-th distinct one is the answer.
// Time: O(n^2) string comparisons   Space: O(1)
import java.util.*;

class Solution {
    public String kthDistinct(String[] arr, int k) {
        for (String s : arr) {                         // every string, in order
            int count = 0;
            for (String other : arr) if (other.equals(s)) count++; // scan the whole list for it
            if (count == 1 && --k == 0) return s;      // distinct, and it's the k-th one
        }
        return "";                                     // fewer than k distinct strings
    }
}

public class Brute { // test harness: T, then T lines "k s1 .. sn"; prints one answer per line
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
