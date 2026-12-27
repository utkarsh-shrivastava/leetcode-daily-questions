// 3894. Traffic Signal Color — BRUTE FORCE (compare with every second)
// https://leetcode.com/problems/traffic-signal-color/
// Idea: write down every second that has a color (0, 30, then 31 all the way to 90) and compare the timer
//   with them one by one. If none of them match, the timer is invalid.
// Time: O(k) for the k = 62 seconds that have a color   Space: O(k)
#include <iostream>
#include <string>
#include <utility>
#include <vector>
using namespace std;

class Solution {
public:
    string trafficSignal(int timer) {
        vector<pair<int, string>> colored = {{0, "Green"}, {30, "Orange"}};
        for (int second = 31; second <= 90; second++) { // every red second: 31, 32, ..., 90
            colored.push_back({second, "Red"});
        }
        for (auto& entry : colored) {                   // compare them one by one
            if (timer == entry.first) return entry.second;
        }
        return "Invalid";                               // matched nothing
    }
};

int main() { // test harness: T, then T timers; prints one color per line
    int t; cin >> t;
    while (t--) {
        int timer; cin >> timer;
        cout << Solution().trafficSignal(timer) << "\n";
    }
}
