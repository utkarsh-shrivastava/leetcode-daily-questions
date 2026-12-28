// 3964. Minimum Lights to Illuminate a Road — OPTIMAL (Difference Array)
// https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
// Idea: write two marks per bulb, +1 where its light starts and -1 right after it ends. The running total is
//   how many bulbs light each spot, so zero means dark. At a dark spot i, the new bulb goes one step to the
//   right (it covers i, i+1, i+2), then we jump past those three.
// Time: O(n)   Space: O(n)
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    int minLights(vector<int>& lights) {
        int n = lights.size();
        vector<int> marks(n + 1, 0);
        for (int i = 0; i < n; i++) {
            if (lights[i] == 0) continue;
            marks[max(0, i - lights[i])]++;                // the light starts here
            marks[min(n - 1, i + lights[i]) + 1]--;        // and has ended here
        }
        vector<int> total(n, 0);                               // total[i] = how many bulbs light spot i
        int running = 0;
        for (int i = 0; i < n; i++) {
            running += marks[i];
            total[i] = running;
        }
        int bulbs = 0, i = 0;
        while (i < n) {
            if (total[i] == 0) {    // dark: new bulb one step to the right
                bulbs++;
                i += 3;             // jump past the three spots it covers
            } else {
                i++;
            }
        }
        return bulbs;
    }
};

int main() { // test harness: T cases of "n" + n numbers; prints one answer per line
    int t; cin >> t;
    while (t--) {
        int n; cin >> n;
        vector<int> lights(n);
        for (int& v : lights) cin >> v;
        cout << Solution().minLights(lights) << "\n";
    }
}
