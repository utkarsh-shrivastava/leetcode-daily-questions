// 3842. Toggle Light Bulbs — BRUTE FORCE (count every bulb)
// https://leetcode.com/problems/toggle-light-bulbs/
// Idea: for every bulb from 1 to 100, scan the whole list and count how many times its number shows up.
//   Every time it shows up we flip it, and it starts off, so an odd count means the bulb is on in the end.
// Time: O(100 * n)   Space: O(1) besides the answer
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        vector<int> on;
        for (int bulb = 1; bulb <= 100; bulb++) {      // every bulb from 1 to 100
            int count = 0;
            for (int b : bulbs) if (b == bulb) count++; // scan the whole list for it
            if (count % 2 == 1) on.push_back(bulb);    // flipped an odd number of times -> on
        }
        return on;                                     // already in ascending order
    }
};

int main() { // test harness: T, then T lines "n b1 .. bn"; prints one list per line
    int t; cin >> t;
    while (t--) {
        int n; cin >> n;
        vector<int> bulbs(n);
        for (int& b : bulbs) cin >> b;
        vector<int> ans = Solution().toggleLightBulbs(bulbs);
        for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
        cout << "\n";
    }
}
