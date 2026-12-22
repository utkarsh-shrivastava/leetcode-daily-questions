// 3545. Minimum Deletions for At Most K Distinct Characters — OPTIMAL (Greedy: count, sort, drop the rarest)
// https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
// Idea: count every letter. If there are d distinct letters and d > k, we must wipe out d - k of them.
//   Wiping a letter costs its count, so greedily wipe the rarest ones: sort the counts and add the smallest d - k.
// Time: O(n + d log d)   Space: O(d)  (d <= 26)
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    int minDeletion(string s, int k) {
        int freq[26] = {0};
        for (char c : s) freq[c - 'a']++;                  // count every letter
        vector<int> counts;
        for (int f : freq) if (f > 0) counts.push_back(f);
        sort(counts.begin(), counts.end());                // rarest first
        int extra = (int) counts.size() - k;               // how many letters must go
        int deleted = 0;
        for (int i = 0; i < extra; i++) deleted += counts[i]; // wipe out the rarest ones
        return deleted;
    }
};

int main() { // test harness: T cases of "s k"; prints one answer per line
    int t; cin >> t;
    while (t--) {
        string s; int k; cin >> s >> k;
        cout << Solution().minDeletion(s, k) << "\n";
    }
}
