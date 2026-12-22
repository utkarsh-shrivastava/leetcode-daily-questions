// 3545. Minimum Deletions for At Most K Distinct Characters — BRUTE FORCE (try every set of letters to keep)
// https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
// Idea: try every group of distinct letters we could keep. If the group has at most k letters, every other
//   letter must be deleted, so count those deletions and keep the smallest answer.
// Time: O(2^d * n) with d distinct letters   Space: O(d)
#include <algorithm>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    int minDeletion(string s, int k) {
        set<char> st(s.begin(), s.end());
        vector<char> letters(st.begin(), st.end());
        int d = letters.size();
        int best = s.size();
        for (int mask = 0; mask < (1 << d); mask++) {             // every group of letters to keep
            if (__builtin_popcount(mask) > k) continue;           // too many distinct letters left
            bool keep[26] = {false};
            for (int i = 0; i < d; i++)
                if (mask >> i & 1) keep[letters[i] - 'a'] = true;
            int deleted = 0;
            for (char c : s) if (!keep[c - 'a']) deleted++;       // delete everything not kept
            best = min(best, deleted);
        }
        return best;
    }
};

int main() { // test harness: T cases of "s k"; prints one answer per line
    int t; cin >> t;
    while (t--) {
        string s; int k; cin >> s >> k;
        cout << Solution().minDeletion(s, k) << "\n";
    }
}
