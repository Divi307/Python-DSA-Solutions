# LEETCODE PROBLEM 53
# MAXIMUM SUBARRAY
# PROBLEM LINK - 'https://leetcode.com/problems/maximum-subarray/?envType=problem-list-v2&envId=array'

'''
Given an integer array nums, we have to find the subarray with the largest sum, and return its sum.
we simply reset the total sum if it goes negetive and change the window. If it's still in positive then 
update the best (max sum).
'''


class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = 0
        best = nums[0]
        for num in nums:
            if total < 0:  # negetive condition
                total = 0
            total += num  # if still positive then add to total
            best = max(best, total) # then update the 'best' (max sum)
        return best # return best
    
'''
this solution gives o(n) time complexity and 0(1) space complexity. 
'''



# test    
result = Solution()
print(result.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))
        
        