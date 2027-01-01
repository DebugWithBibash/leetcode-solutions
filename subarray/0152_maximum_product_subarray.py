"""
Maximum Product Subarray (LeetCode 152) - Medium
https://leetcode.com/problems/maximum-product-subarray/

Idea: A negative number can turn the smallest product into the biggest.
So at each number, keep both the biggest and the smallest product ending there.

First try: I had mini, maxi, currentMax and highest, but got stuck on
what to put inside max(). Working out a and b first made it clear.
Time: O(n)   Space: O(1)
"""


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        mini = nums[0]
        maxi = nums[0]
        biggest = nums[0]

        for i in range(1, len(nums)):
            a = mini * nums[i]
            b = maxi * nums[i]

            maxi = max(a, b, nums[i])
            mini = min(a, b, nums[i])

            if maxi > biggest:
                biggest = maxi

        return biggest


if __name__ == "__main__":
    print(Solution().maxProduct([2, 3, -2, 4]))   # 6
    print(Solution().maxProduct([-2, 0, -1]))     # 0
    print(Solution().maxProduct([-2, 3, -4]))     # 24
