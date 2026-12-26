// 3842. Toggle Light Bulbs — OPTIMAL (Hash Set)
// https://leetcode.com/problems/toggle-light-bulbs/
// Idea: keep a set that holds only the bulbs that are on. Walk the list once: if the number is already in the set,
//   the bulb is on, so remove it; if it's not, add it. Then sort what's left in the set.
// Time: O(n log n) (one pass with O(1) average set operations, plus the sort)   Space: O(n)
#include <algorithm>
#include <iostream>
#include <unordered_set>
#include <vector>
using namespace std;

class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        unordered_set<int> on;                         // only the bulbs that are on; all start off
        for (int b : bulbs) {                          // one pass over the list
            if (on.count(b)) on.erase(b);              // it's on -> switch it off
            else on.insert(b);                         // it's off -> switch it on
        }
        vector<int> ans(on.begin(), on.end());
        sort(ans.begin(), ans.end());                  // ascending order
        return ans;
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
