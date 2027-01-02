"""
4Sum (LeetCode 18) - Medium
https://leetcode.com/problems/4sum/
From: takeUforward (https://takeuforward.org)

Idea: It is 3Sum inside one more loop. Sort the list, i picks the first
number, j picks the second, and left and right find the last two.
Skip the same number for i, j and left, so no group is saved twice.

First try:
- I wrote i > 1 instead of i > 0, so I got the same group two times.
- It crashed on [2, 2, 2, 2], because the inner while also needs left < right.
- I moved left and right before saving the group. I have to save first.
Time: O(n^3)   Space: O(1) extra, not counting the answer and the sort
"""


class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        newlist = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, len(nums)):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                left = j + 1
                right = len(nums) - 1

                while left < right:
                    total = nums[i] + nums[j] + nums[left] + nums[right]

                    if total == target:
                        newlist.append([nums[i], nums[j], nums[left], nums[right]])
                        left += 1
                        right -= 1

                        while left < right and nums[left] == nums[left - 1]:
                            left += 1

                    elif total > target:
                        right -= 1

                    else:
                        left += 1

        return newlist


if __name__ == "__main__":
    print(Solution().fourSum([1, -2, 3, 5, 7, 9], 7))  # [[-2, 1, 3, 5]]
    print(Solution().fourSum([2, 2, 2, 2], 8))         # [[2, 2, 2, 2]]
    print(Solution().fourSum([1, 2, 3], 6))            # []
