"""
Two Sum (LeetCode 1) - Easy
https://leetcode.com/problems/two-sum/

Idea: Save each number and its position in a dictionary.
For each number, check if the number I need is already there.

First try: check every pair with two loops, O(n^2).
Time: O(n)   Space: O(n)
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            need = target - nums[i]
            if need in seen:
                return [seen[need], i]
            seen[nums[i]] = i


if __name__ == "__main__":
    print(Solution().twoSum([2, 7, 11, 15], 9))  # [0, 1]
    print(Solution().twoSum([3, 3], 6))          # [0, 1]