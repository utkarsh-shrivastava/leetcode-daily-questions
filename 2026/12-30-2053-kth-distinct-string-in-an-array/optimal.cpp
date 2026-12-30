// 2053. Kth Distinct String in an Array — OPTIMAL (Hash Map)
// https://leetcode.com/problems/kth-distinct-string-in-an-array/
// Idea: pass 1 counts every string in a hash map. Pass 2 walks the list again, in the original order: every string
//   with a count of one takes one off k, and when k hits zero, that string is the answer.
// Time: O(n) (two passes; strings are at most 5 letters, so hashing one is O(1))   Space: O(n)
#include <iostream>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;

class Solution {
public:
    string kthDistinct(vector<string>& arr, int k) {
        unordered_map<string, int> count;
        for (const string& s : arr) count[s]++;        // pass 1: count every string
        for (const string& s : arr) {                  // pass 2: same list, original order
            if (count[s] == 1 && --k == 0) return s;   // distinct -> take one off k; zero -> the answer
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
