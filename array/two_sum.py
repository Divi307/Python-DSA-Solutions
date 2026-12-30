# LEETCODE PROBLEM 1
# TWO SUM
# PROBLEM LINK - 'https://leetcode.com/problems/two-sum/description/'

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = {}  # hash map to keep track of what is seen and what is not
        for i, val in enumerate(nums):
            compliment = target - val   # find the possible number to search for satisfying target requirement
            if compliment in nums:  # if compliment is found then, success! you found both indexes
                return [nums[compliment], i]
            seen[val] = i # if not then add the index to seen{} hashmap.
        

