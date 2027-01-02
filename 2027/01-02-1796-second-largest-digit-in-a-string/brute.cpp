// 1796. Second Largest Digit in a String — BRUTE FORCE (sort every digit)
// https://leetcode.com/problems/second-largest-digit-in-a-string/
// Idea: pull out every digit, sort them from biggest to smallest, then walk down until the value changes.
//   The first value that isn't the biggest is the answer. If it never changes, return -1.
// Time: O(n log n) (sorting up to n digits)   Space: O(n)
#include <algorithm>
#include <cctype>
#include <functional>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    int secondHighest(string s) {
        vector<int> digits;
        for (char c : s) if (isdigit(c)) digits.push_back(c - '0');  // pull out every digit
        sort(digits.begin(), digits.end(), greater<int>());          // biggest to smallest
        for (int d : digits) {                                       // walk down until the value changes
            if (d != digits[0]) return d;                            // first value below the biggest
        }
        return -1;                                                   // no digits, or only one distinct digit
    }
};

int main() { // test harness: T, then T strings (one per line); prints one answer per line
    int t;
    cin >> t;
    while (t--) {
        string s;
        cin >> s;
        cout << Solution().secondHighest(s) << "\n";
    }
}
