"""
Majority Element-I (LeetCode 169) - Easy
https://leetcode.com/problems/majority-element/
From: takeUforward (https://takeuforward.org)

Idea: Count each number in a dictionary, then return the one
that appears more than n/2 times.

Time: O(n)   Space: O(n)
"""


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = {}
        n = len(nums) / 2
        for i in nums:
            count[i] = count.get(i, 0) + 1

        for key, value in count.items():
            if value > n:
                return key


if __name__ == "__main__":
    print(Solution().majorityElement([7, 0, 0, 1, 7, 7, 2, 7, 7]))  # 7
    print(Solution().majorityElement([1, 1, 1, 2, 1, 2]))           # 1
    print(Solution().majorityElement([-1, -1, -1, -1]))             # -1
