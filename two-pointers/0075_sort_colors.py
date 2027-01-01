"""
Sort Colors / Sort 0s, 1s and 2s (LeetCode 75) - Medium
https://leetcode.com/problems/sort-colors/
From: takeUforward (https://takeuforward.org)

Idea: There are only three values, so I know where they go.
low is the next place for a 0, high is the next place for a 2,
and mid checks every number. The 1s end up in the middle.

After swapping a 2, mid stays, because the number that came
from high is not checked yet.

First try: compare each number with every other number and swap, O(n^2).
Time: O(n)   Space: O(1)
"""


class Solution:
    def sortZeroOneTwo(self, nums: list[int]) -> None:
        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:
            if nums[mid] == 2:
                nums[high], nums[mid] = nums[mid], nums[high]
                high -= 1

            elif nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1

            else:
                mid += 1


if __name__ == "__main__":
    for nums in ([1, 0, 2, 1, 0], [2, 0, 2, 1, 1, 0], []):
        Solution().sortZeroOneTwo(nums)
        print(nums)
    # [0, 0, 1, 1, 2]
    # [0, 0, 1, 1, 2, 2]
    # []
