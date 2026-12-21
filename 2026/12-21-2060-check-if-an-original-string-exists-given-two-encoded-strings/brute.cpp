// 2060. Check if an Original String Exists Given Two Encoded Strings — BRUTE FORCE (every reading of both strings)
// https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
// Idea: write out every way to read s1 and every way to read s2. A number becomes that many blanks ('?'), a letter
//   stays a letter. Then compare every pair: same length, and wherever both have a letter, the letters match.
// Time: O(R1 * R2 * L), where R = readings of a string (a 3-digit group has 4, so up to 4^10, about a million)
//   and L = the length of a reading.   Space: O((R1 + R2) * L)
#include <cctype>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    bool possiblyEquals(string s1, string s2) {
        vector<string> first = readings(s1), second = readings(s2);
        for (auto& a : first)
            for (auto& b : second)
                if (match(a, b)) return true;              // compare every pair
        return false;
    }

private:
    // every way to read s, with '?' for each hidden letter
    vector<string> readings(const string& s) {
        if (s.empty()) return {""};
        vector<string> out;
        if (isalpha(s[0])) {
            for (auto& rest : readings(s.substr(1))) out.push_back(s[0] + rest);
            return out;
        }
        int num = 0;
        for (size_t k = 0; k < s.size() && isdigit(s[k]); k++) { // read 1 digit, 2 digits, 3 digits...
            num = num * 10 + (s[k] - '0');
            for (auto& rest : readings(s.substr(k + 1))) out.push_back(string(num, '?') + rest);
        }
        return out;
    }

    bool match(const string& a, const string& b) {
        if (a.size() != b.size()) return false;
        for (size_t i = 0; i < a.size(); i++)
            if (a[i] != b[i] && a[i] != '?' && b[i] != '?') return false;
        return true;
    }
};

int main() { // test harness: T, then T lines of "s1 s2"; prints true/false per line
    int t; cin >> t;
    while (t--) {
        string a, b; cin >> a >> b;
        cout << (Solution().possiblyEquals(a, b) ? "true" : "false") << "\n";
    }
}
