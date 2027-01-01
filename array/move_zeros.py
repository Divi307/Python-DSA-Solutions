# LEETCODE PROBLEM 283
# MOVE ZEROS
# PROBLEM LINK - 'https://leetcode.com/problems/move-zeroes/description/'

'''
Given an integer array nums, move all 0's to the end of it while maintaining the relative order of the non-zero elements.
We will use two pointers l and r. r moves while l is just incremented by 1 after zero is found and swapped by nums[r].
'''

class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        l = 0
        for r in range(len(nums)):
            if nums[r] != 0:    # increment r until nums[r] is equal to 0 by skipping this 'if' block
                nums[l], nums[r] = nums[r], nums[l]  # when nums[r] != 0, then swap the non zero element at r with l (initialized as 0 in first iteration). 
                l += 1 # increment l by 1

'''
if first element is non zero then l and r move together until nums[r] == 0 is found.
so l will only be idle at nums[l] == 0 and r moves forward without swapping until nums[r] != 0.
this changes nums in place by moving all zeros at end and not changing the order of non zero elements in nums.
'''


# test
nums = [0,1,0,3,12]
result = Solution()
result.moveZeroes(nums)
print(nums)

