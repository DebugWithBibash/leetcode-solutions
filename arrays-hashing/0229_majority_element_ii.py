"""
Majority Element-II (LeetCode 229) - Medium
https://leetcode.com/problems/majority-element-ii/
From: takeUforward (https://takeuforward.org)

Idea: Count each number in a dictionary, then keep the ones
that appear more than n/3 times.

Time: O(n)   Space: O(n)
"""


class Solution:
    def majorityElementTwo(self, nums: list[int]) -> list[int]:
        n = len(nums)
        target = n / 3
        count = {}
        new = []

        for i in nums:
            count[i] = count.get(i, 0) + 1

        for key, value in count.items():
            if value > target:
                new.append(key)

        return new


if __name__ == "__main__":
    print(Solution().majorityElementTwo([1, 2, 1, 1, 3, 2]))        # [1]
    print(Solution().majorityElementTwo([1, 2, 1, 1, 3, 2, 2]))     # [1, 2]
    print(Solution().majorityElementTwo([1, 2, 1, 1, 3, 2, 2, 3]))  # [1, 2]
