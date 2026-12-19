// 1961. Check If String Is a Prefix of Array — OPTIMAL (two pointers)
// https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
// Idea: one pointer walks along s, the other walks through the words. Every letter of the next word must match
//   the letter under the s pointer. If s runs out in the middle of a word, or a letter differs, the answer is false.
//   If s runs out exactly at the end of a word, the answer is true.
// Time: O(len(s)) (we stop as soon as s is used up)   Space: O(1)
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        size_t i = 0;                                        // pointer into s
        for (const string& w : words) {                      // pointer through the words
            for (char ch : w) {
                if (i == s.size() || s[i] != ch) return false; // s ran out mid-word, or a letter differs
                i++;
            }
            if (i == s.size()) return true;                  // s ended exactly at a word boundary
        }
        return false;                                        // used every word and s still has letters left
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
