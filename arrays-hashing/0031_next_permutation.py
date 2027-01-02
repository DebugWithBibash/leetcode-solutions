"""
Next Permutation (LeetCode 31) - Medium
https://leetcode.com/problems/next-permutation/
From: takeUforward (https://takeuforward.org)

Idea: Go from the right and find the first number that is smaller than
the one after it. That is the break point.
Swap it with the first bigger number from the right, then reverse
everything after the break point to make that part as small as possible.
If there is no break point, it is the last permutation, so sort the list.

Time: O(n), or O(n log n) at most when it has to sort
Space: O(1) extra, not counting the sort
"""


class Solution:
    def nextPermutation(self, nums: list[int]) -> list[int]:
        bk_point = -1

        for i in range(len(nums) - 2, -1, -1):
            if nums[i + 1] > nums[i]:
                bk_point = i
                break

        if bk_point == -1:
            nums.sort()

        else:
            for i in range(len(nums) - 1, bk_point, -1):
                if nums[i] > nums[bk_point]:
                    nums[bk_point], nums[i] = nums[i], nums[bk_point]
                    break

            first = bk_point + 1
            last = len(nums) - 1

            while first < last:
                nums[first], nums[last] = nums[last], nums[first]
                first += 1
                last -= 1

        return nums


if __name__ == "__main__":
    print(Solution().nextPermutation([1, 2, 3]))  # [1, 3, 2]
    print(Solution().nextPermutation([3, 2, 1]))  # [1, 2, 3]
    print(Solution().nextPermutation([1, 1, 5]))  # [1, 5, 1]
