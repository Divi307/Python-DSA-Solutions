# LEETCODE PROBLEM 167
# TWO SUM 2
# PROBLEM LINK - 'https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/?envType=problem-list-v2&envId=array'

class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        l, r = 0, len(numbers)-1
        while l < r:
            total = numbers[l] + numbers[r]
            if total == target:   # found the right l and r
                return [l + 1, r + 1] 
            if total < target:    # r is too big
                l += 1
            else:                 # l is to small
                r -= 1      
    
result = Solution()
print(result.twoSum([2,7,11,15],9))     
             