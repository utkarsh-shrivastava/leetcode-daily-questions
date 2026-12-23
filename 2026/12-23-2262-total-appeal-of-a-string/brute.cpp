// 2262. Total Appeal of A String — BRUTE FORCE (every substring, grow a set of letters)
// https://leetcode.com/problems/total-appeal-of-a-string/
// Idea: pick every start, then extend the substring one letter at a time, keeping a set of the letters seen.
//   The appeal of each substring is the size of that set, so add it to the total.
// Time: O(n^2)   Space: O(1)  (the set holds at most 26 letters)
#include <iostream>
#include <string>
using namespace std;

class Solution {
public:
    long long appealSum(string s) {
        long long total = 0;
        int n = s.size();
        for (int i = 0; i < n; i++) {                 // every start
            bool seen[26] = {false};
            int distinct = 0;
            for (int j = i; j < n; j++) {             // extend the substring s[i..j]
                int c = s[j] - 'a';
                if (!seen[c]) { seen[c] = true; distinct++; }
                total += distinct;                    // appeal = number of distinct letters
            }
        }
        return total;
    }
};

int main() { // test harness: T cases, one string per line; prints one answer per line
    int t; cin >> t;
    while (t--) {
        string s; cin >> s;
        cout << Solution().appealSum(s) << "\n";
    }
}
