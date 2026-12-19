// 1961. Check If String Is a Prefix of Array — BRUTE FORCE (build every prefix string)
// https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
// Idea: there are only n prefix strings: words[0], words[0]+words[1], and so on.
//   Build each one from scratch by gluing the first k words together, and check if it equals s.
// Time: O(n * L) where L is the total length of the words (each prefix is rebuilt)   Space: O(L)
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        for (int k = 1; k <= (int)words.size(); k++) {
            string prefix;
            for (int j = 0; j < k; j++) prefix += words[j];  // glue the first k words together again
            if (prefix == s) return true;                     // one of the prefix strings is exactly s
        }
        return false;
    }
};

int main() { // test harness: T cases of "s n" + n words; prints true/false per case
    int t; cin >> t;
    while (t--) {
        string s; int n; cin >> s >> n;
        vector<string> words(n);
        for (auto& w : words) cin >> w;
        cout << (Solution().isPrefixString(s, words) ? "true" : "false") << "\n";
    }
}
