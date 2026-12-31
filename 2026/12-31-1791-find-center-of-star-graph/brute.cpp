// 1791. Find Center of Star Graph — BRUTE FORCE (count every node's edges from scratch)
// https://leetcode.com/problems/find-center-of-star-graph/
// Idea: take every node, scan the whole edge list, and count how many edges it is in.
//   The node that is in all n - 1 edges is the center.
// Time: O(n^2)   Space: O(1)
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    int findCenter(vector<vector<int>>& edges) {
        int n = edges.size() + 1;
        for (int node = 1; node <= n; node++) {        // try every node
            int count = 0;
            for (auto& e : edges) {                    // scan the whole list for it
                if (e[0] == node || e[1] == node) count++;
            }
            if (count == n - 1) return node;           // in every edge -> it's the center
        }
        return -1;                                     // never happens: the input is always a star
    }
};

int main() { // test harness: T, then T lines "u1 v1 u2 v2 ..."; prints one answer per line
    string line;
    getline(cin, line);
    int t = stoi(line);
    while (t--) {
        getline(cin, line);
        stringstream in(line);
        vector<vector<int>> edges;
        for (int u, v; in >> u >> v;) edges.push_back({u, v});
        cout << Solution().findCenter(edges) << "\n";
    }
}
