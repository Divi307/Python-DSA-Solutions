# LEETCODE PROBLEM 169
# MAJORITY ELEMENT
# PROBLEM LINK - 'https://leetcode.com/problems/majority-element/'

'''
we have to return the number in the array which appears more than len(nums)//2 times in the given array.
our approach is to sort the array first and the number which appears more than half of length of array will be 
at the middle index of array after the sort. simply return the middle index.
'''


class Solution(object):
    def majorityElement(self, nums):
        nums.sort()                 # sort. now the majority element is in the middle index of nums
        return nums(len(nums)//2)   # return middle index (the majority element)


# test     
result = Solution()
print(result.majorityElement([4,4,5,3,3,3,3,3]))