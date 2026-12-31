"""
Kth Distinct String in an Array (LeetCode 2053) - Easy
https://leetcode.com/problems/kth-distinct-string-in-an-array/

Idea: Count each string in a dictionary, then keep the ones with a count of 1.

First try: add and remove from a list. It passed 60/66 tests,
because a string that appears 3 times was added again.
Time: O(n)   Space: O(n)
"""


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = {}
        new = []
        for i in arr:
            count[i] = count.get(i, 0) + 1

        for key, value in count.items():
            if value == 1:
                new.append(key)

        if k <= len(new):
            return new[k - 1]
        return ""


if __name__ == "__main__":
    print(Solution().kthDistinct(["d", "b", "c", "b", "c", "a"], 2))  # a
    print(Solution().kthDistinct(["a", "a", "a"], 1)) 