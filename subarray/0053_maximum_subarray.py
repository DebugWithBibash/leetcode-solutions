"""
Kadane's Algorithm / Maximum Subarray (LeetCode 53) - Medium
https://leetcode.com/problems/maximum-subarray/
From: takeUforward (https://takeuforward.org)

Idea: At each number, either add it to the current subarray or
start a new subarray from it, whichever is bigger. Keep the best sum seen.

Time: O(n)   Space: O(1)
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        if len(nums) == 0:
            return 0

        currentMax = nums[0]
        maximum = nums[0]

        for i in range(1, len(nums)):
            currentMax = max(nums[i], currentMax + nums[i])

            if currentMax > maximum:
                maximum = currentMax

        return maximum


if __name__ == "__main__":
    print(Solution().maxSubArray([2, 3, 5, -2, 7, -4]))        # 15
    print(Solution().maxSubArray([-2, -3, -7, -2, -10, -4]))   # -2
    print(Solution().maxSubArray([-1, 2, 3, -1, 2, -6, 5]))    # 6
