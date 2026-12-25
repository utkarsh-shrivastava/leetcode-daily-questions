// 672. Bulb Switcher II — BRUTE FORCE (try every sequence of presses)
// https://leetcode.com/problems/bulb-switcher-ii/
// Idea: all n bulbs start on. For each of the `presses` presses, try all four buttons, so we walk through every
//   sequence of presses (4 to the power of presses of them), simulate each one, and count the different statuses.
// Time: O(4^presses * presses * n)   Space: O(4^presses * n) in the worst case for the set
#include <iostream>
#include <set>
#include <vector>
using namespace std;

class Solution {
    int n;
    set<vector<bool>> seen;

    vector<bool> press(const vector<bool>& bulbs, int button) {
        vector<bool> out = bulbs;
        for (int j = 0; j < n; j++) {
            int label = j + 1;
            if (button == 1 || (button == 2 && label % 2 == 0) || (button == 3 && label % 2 == 1) ||
                (button == 4 && label % 3 == 1))
                out[j] = !out[j];
        }
        return out;
    }

    void go(const vector<bool>& bulbs, int left) {    // try every button for every press left
        if (left == 0) { seen.insert(bulbs); return; } // one finished sequence -> one status
        for (int button = 1; button <= 4; button++) go(press(bulbs, button), left - 1);
    }

public:
    int flipLights(int n, int presses) {
        this->n = n;
        seen.clear();
        go(vector<bool>(n, true), presses);            // all bulbs start on
        return (int) seen.size();
    }
};

int main() { // test harness: T cases "n presses"; prints one answer per line
    int t; cin >> t;
    while (t--) { int n, p; cin >> n >> p; cout << Solution().flipLights(n, p) << "\n"; }
}
