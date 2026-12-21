// 2060. Check if an Original String Exists Given Two Encoded Strings — OPTIMAL (dynamic programming on the gap)
// https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
// Idea: keep a pointer on each string and one number, the gap: how many hidden letters (blanks) s1 is ahead of s2.
//   Negative means s2 is ahead. Whoever is behind moves next: a letter fills one blank, a number (1, 2 or 3 digits)
//   jumps that far. When the gap is zero, a number may move ahead, but two letters must match.
//   Both strings finished with gap zero = true.
//   Remember every (i, j, gap) already tried, so no spot is solved twice.
// A group has at most 3 digits, so the gap always stays between -999 and 999.
// Time: O(n * m * 1000)   Space: O(n * m * 1000)
#include <bitset>
#include <cctype>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class Solution {
    static const int OFFSET = 1000;                        // the gap can be negative, so shift it
    string a, b;
    vector<vector<bitset<2 * OFFSET>>> failed;             // spots already tried that lead nowhere

public:
    bool possiblyEquals(string s1, string s2) {
        a = s1; b = s2;
        failed.assign(a.size() + 1, vector<bitset<2 * OFFSET>>(b.size() + 1));
        return solve(0, 0, 0);
    }

private:
    bool solve(int i, int j, int gap) {
        if (i == (int)a.size() && j == (int)b.size()) return gap == 0; // both finished and level
        if (failed[i][j][gap + OFFSET]) return false;      // same pointers, same gap: already solved
        bool ok = tryMoves(i, j, gap);
        if (!ok) failed[i][j][gap + OFFSET] = true;
        return ok;
    }

    bool tryMoves(int i, int j, int gap) {
        int n = a.size(), m = b.size();
        if (gap <= 0 && i < n && isdigit(a[i])) { // s1 is not ahead: reads a number: try 1, 2 or 3 digits
            int num = 0;
            for (int k = i; k < n && isdigit(a[k]); k++) {
                num = num * 10 + (a[k] - '0');
                if (solve(k + 1, j, gap + num)) return true;
            }
            return false;
        }
        if (gap >= 0 && j < m && isdigit(b[j])) { // s2 is not ahead: reads a number: try 1, 2 or 3 digits
            int num = 0;
            for (int k = j; k < m && isdigit(b[k]); k++) {
                num = num * 10 + (b[k] - '0');
                if (solve(i, k + 1, gap - num)) return true;
            }
            return false;
        }
        if (gap > 0) return j < m && solve(i, j + 1, gap - 1); // s1 is ahead: s2's letter fills a blank
        if (gap < 0) return i < n && solve(i + 1, j, gap + 1); // s2 is ahead: s1's letter fills a blank
        // level: nothing is hidden, so the two letters must match
        return i < n && j < m && a[i] == b[j] && solve(i + 1, j + 1, 0);
    }
};

int main() { // test harness: T, then T lines of "s1 s2"; prints true/false per line
    int t; cin >> t;
    while (t--) {
        string a, b; cin >> a >> b;
        cout << (Solution().possiblyEquals(a, b) ? "true" : "false") << "\n";
    }
}
