// 278. First Bad Version — OPTIMAL (Binary Search)
// https://leetcode.com/problems/first-bad-version/
// Idea: all the good versions come first, then all the bad ones. So one check in the middle rules out half of them:
//   middle is good -> the answer is after it, middle is bad -> the answer is the middle or something before it.
// Time: O(log n)   Space: O(1)
import java.util.*;

class VersionControl { // test stand-in: LeetCode hides this class and gives you isBadVersion()
    static int firstBad = 1;
    boolean isBadVersion(int version) { return version >= firstBad; }
}

class Solution extends VersionControl { // on LeetCode: "public class Solution extends VersionControl"
    public int firstBadVersion(int n) {
        int low = 1, high = n;                         // the answer is always between low and high
        while (low < high) {
            int mid = low + (high - low) / 2;          // not (low + high) / 2: that can overflow
            if (isBadVersion(mid)) high = mid;         // mid itself could be the first bad one, so keep it
            else low = mid + 1;                        // mid and everything before it is good
        }
        return low;                                    // low and high meet at the first bad version
    }
}

public class Optimal { // test harness: T, then T lines "n bad"; prints one answer per line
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
