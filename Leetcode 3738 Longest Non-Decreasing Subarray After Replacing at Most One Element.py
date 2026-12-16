'''
Leetcode 3738 Longest Non-Decreasing Subarray After Replacing at Most One Element
 
You are given an integer array nums.

You are allowed to replace at most one element in the array with any other integer value of your choice.

Return the length of the longest non-decreasing subarray that can be obtained after performing at most one replacement.

An array is said to be non-decreasing if each element is greater than or equal to its previous one (if it exists).

 

Example 1:

Input: nums = [1,2,3,1,2]

Output: 4

Explanation:

Replacing nums[3] = 1 with 3 gives the array [1, 2, 3, 3, 2].

The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.

Example 2:

Input: nums = [2,2,2,2,2]

Output: 5

Explanation:

All elements in nums are equal, so it is already non-decreasing and the entire nums forms a subarray of length 5.

 

Constraints:

1 <= nums.length <= 105
-109 <= nums[i] <= 109​​​​​​​

'''

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = [1] * n, [1] * n  # the non-decreasing run that ends at i, that starts at i
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(max(left) + 1, n)  # a whole run and one replaced neighbour
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:  # nums[i] replaced: two runs glued together
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans
