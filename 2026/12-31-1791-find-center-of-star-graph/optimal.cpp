// 1791. Find Center of Star Graph — OPTIMAL (Node Degree: compare two edges)
// https://leetcode.com/problems/find-center-of-star-graph/
// Idea: an outer node has a degree of one, so it shows up in one edge and never again. Every edge touches the center,
//   so the first two edges share exactly one node, and that node is the center.
// Time: O(1)   Space: O(1)
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    int findCenter(vector<vector<int>>& edges) {
        int u = edges[0][0], v = edges[0][1];          // the center is one of these two
        if (u == edges[1][0] || u == edges[1][1]) return u; // u shows up twice -> its degree is at least two
        return v;                                      // u is an outer node, so it must be v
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
