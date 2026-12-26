# LEETCODE PROBLEM 219
# CONTAINS DUPLICATE 2
# PROBLEM LINK - 'https://leetcode.com/problems/contains-duplicate-ii/description/'

'''
we will use hash map here to keep track of last seen index for each item in nums.
if item is in hash map AND the absolute value of difference of current index and last index <= k, then return true
only when the 'if' block is executed then 'True' is returned. else we just update the last seen index of each item.
'''

class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        seen = {}  
        for i, num in enumerate(nums):   # enumerate to get index and value of each item
            if num in seen and i-seen[num] <= k:  # if duplicate item and the absolute value of index difference (current - last seen) <= k,
                return True                       # return true
            seen[num] = i                         # if any of the conditions is not true then just update the last seen index of the item.
        return False                              # return false if abs(i-j) is not <= k in the given nums array


# test
result  = Solution()
print(result.containsNearbyDuplicate([1,2,3,4,1,2,4,3], 3))