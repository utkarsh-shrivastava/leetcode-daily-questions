// 2262. Total Appeal of A String — OPTIMAL (Dynamic Programming: substrings ending here + last seen position)
// https://leetcode.com/problems/total-appeal-of-a-string/
// Idea: let cur = total appeal of all substrings that END at the current letter. Moving one letter right,
//   every old substring is extended by this letter, plus the new one-letter substring. The new letter only
//   adds 1 to the substrings that didn't contain it yet: those that start after its last position.
//   So cur = cur + (i - last[c]), and the answer is the sum of cur over every i.
// Time: O(n)   Space: O(1)  (26 last positions)
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    long long appealSum(string s) {
        vector<int> last(26, -1);                     // last position of each letter
        long long cur = 0, total = 0;                 // cur = total appeal of substrings ending at i
        for (int i = 0; i < (int) s.size(); i++) {
            int c = s[i] - 'a';
            cur += i - last[c];                       // substrings ending here that see c for the first time
            total += cur;                             // add every substring ending at i
            last[c] = i;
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
