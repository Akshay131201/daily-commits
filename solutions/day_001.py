# Day 1 - Two Sum
# Problem: Given an array of integers nums and an integer target,
# return indices of the two numbers that add up to target.
# Link: https://leetcode.com/problems/two-sum/

# Time Complexity: O(n)
# Space Complexity: O(n)

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i

# Test
print(two_sum([2, 7, 11, 15], 9))  # Output: [0, 1]
print(two_sum([3, 2, 4], 6))       # Output: [1, 2]
