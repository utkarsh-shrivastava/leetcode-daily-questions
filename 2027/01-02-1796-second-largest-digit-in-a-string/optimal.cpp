// 1796. Second Largest Digit in a String — OPTIMAL (Running Maximum, top two)
// https://leetcode.com/problems/second-largest-digit-in-a-string/
// Idea: walk the string once and remember only two digits: the largest and the second largest so far.
//   A bigger digit takes first place and the old largest drops to second. A digit in between takes second place.
//   A digit equal to the largest changes nothing, so copies never count twice.
// Time: O(n) (one pass)   Space: O(1)
#include <cctype>
#include <iostream>
#include <string>
using namespace std;

class Solution {
public:
    int secondHighest(string s) {
        int largest = -1, second = -1;             // both places start empty
        for (char c : s) {
            if (!isdigit(c)) continue;  // letters are skipped
            int d = c - '0';
            if (d > largest) {                     // new largest: the old one drops to second
                second = largest;
                largest = d;
            } else if (d < largest && d > second) { // in between: takes second place
                second = d;
            }
        }
        return second;                             // still -1 if nobody took second place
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
