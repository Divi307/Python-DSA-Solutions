# LEETCODE PROBLEM 35
# SEARCH INSERT POSITION
# PROBLEM LINK - 'https://leetcode.com/problems/search-insert-position/?envType=problem-list-v2&envId=array'

# by looking at the problem we can definately judge that this is a binary search problem.
# the algorith is simple- split array into half and find in which part the does the target resides.
# finally if there is nothing to split and nums[mid] == target, then return mid. if it doesnt then simply 
# return the smaller index (it will always be greater than index 0 and smaller than index len(nums)-1) 
# so everytime min index is the correct index to insert missing element.  


class Solution(object):
    def searchInsert(self, nums, target):
        min,max = 0, len(nums)-1
        while min <= max:
            mid = max - (max-min)//2 # finding mid
            
            if nums[mid] == target:
                return mid   # target found
            elif nums[mid] < target:
                min = mid + 1   # updating min above current mid to update the searching range.
            else:
                max = mid - 1  # updating max below current mid to update the searching range.
        
        return min  # missing target's ideal inserting index
            
result = Solution()       
# print(result.searchInsert([2, 5, 8, 12, 16, 23, 38, 56, 72, 91],4))