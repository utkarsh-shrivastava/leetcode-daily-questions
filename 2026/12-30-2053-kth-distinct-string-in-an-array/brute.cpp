// 2053. Kth Distinct String in an Array — BRUTE FORCE (count every string from scratch)
// https://leetcode.com/problems/kth-distinct-string-in-an-array/
// Idea: go through the list, and for each string scan the whole list again to count how many times it shows up.
//   A count of one means it's distinct. The k-th distinct one is the answer.
// Time: O(n^2) string comparisons   Space: O(1)
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    string kthDistinct(vector<string>& arr, int k) {
        for (const string& s : arr) {                  // every string, in order
            int count = 0;
            for (const string& other : arr) if (other == s) count++; // scan the whole list for it
            if (count == 1 && --k == 0) return s;      // distinct, and it's the k-th one
        }
        return "";                                     // fewer than k distinct strings
    }
};

int main() { // test harness: T, then T lines "k s1 .. sn"; prints one answer per line
    string line;
    getline(cin, line);
    int t = stoi(line);
    while (t--) {
        getline(cin, line);
        stringstream in(line);
        int k; in >> k;
        vector<string> arr;
        for (string s; in >> s;) arr.push_back(s);
        cout << Solution().kthDistinct(arr, k) << "\n";
    }
}
