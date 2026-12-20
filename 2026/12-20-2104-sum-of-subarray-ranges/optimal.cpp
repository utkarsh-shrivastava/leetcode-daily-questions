// 2104. Sum of Subarray Ranges — OPTIMAL (monotonic stack, contribution of each number)
// https://leetcode.com/problems/sum-of-subarray-ranges/
// Idea: the sum of all ranges = (sum of every subarray's largest) - (sum of every subarray's smallest).
//   Flip the question: in how many subarrays is nums[i] the largest? Find how far it reaches left and right
//   before a bigger number blocks it; that is left x right subarrays, so it adds nums[i] x left x right.
//   A monotonic stack finds those walls for every number in one pass. Do the same for the smallest and subtract.
//   Ties: a number stops at a bigger one on its left, but at a bigger-or-equal one on its right, so a subarray
//   with two equal largest numbers is counted only once.
// Time: O(n)   Space: O(n)
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        return sumOf(nums, true) - sumOf(nums, false);
    }

private:
    // sum over all subarrays of their largest (largest = true) or smallest (largest = false)
    long long sumOf(const vector<int>& nums, bool largest) {
        int n = nums.size();
        long long total = 0;
        vector<int> stack;                                 // indexes, each one 'beaten' by the one below it
        for (int j = 0; j <= n; j++) {                     // j == n is a sentinel that empties the stack
            while (!stack.empty() && (j == n || !beats(nums[stack.back()], nums[j], largest))) {
                int i = stack.back(); stack.pop_back();    // nums[j] is the right wall for nums[i]
                long long left = i - (stack.empty() ? -1 : stack.back()); // the new top is the left wall
                long long right = j - i;
                total += nums[i] * left * right;           // nums[i] wins left x right subarrays
            }
            if (j < n) stack.push_back(j);
        }
        return total;
    }

    bool beats(int a, int b, bool largest) { return largest ? a > b : a < b; }
};

int main() { // test harness: T cases of "n" + n numbers; prints one answer per line
    int t; cin >> t;
    while (t--) {
        int n; cin >> n;
        vector<int> nums(n);
        for (auto& x : nums) cin >> x;
        cout << Solution().subArrayRanges(nums) << "\n";
    }
}
