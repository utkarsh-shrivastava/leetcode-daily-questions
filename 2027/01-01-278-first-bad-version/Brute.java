// 278. First Bad Version — BRUTE FORCE (check every version in order)
// https://leetcode.com/problems/first-bad-version/
// Idea: start at version 1 and check them one by one. The first one that is bad is the answer.
// Time: O(n)   Space: O(1)
import java.util.*;

class VersionControl { // test stand-in: LeetCode hides this class and gives you isBadVersion()
    static int firstBad = 1;
    boolean isBadVersion(int version) { return version >= firstBad; }
}

class Solution extends VersionControl { // on LeetCode: "public class Solution extends VersionControl"
    public int firstBadVersion(int n) {
        for (int version = 1; version < n; version++) { // one by one, from the start
            if (isBadVersion(version)) return version; // the first bad one we meet
        }
        return n;                                      // all the others are good, so it's the last one
    }
}

public class Brute { // test harness: T, then T lines "n bad"; prints one answer per line
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int n = in.nextInt();
            VersionControl.firstBad = in.nextInt();
            out.append(new Solution().firstBadVersion(n)).append('\n');
        }
        System.out.print(out);
    }
}
