# LEETCODE PROBLEM 11
# MERGE SORTED ARRAY
# PROBLEM LINK - 'https://leetcode.com/problems/container-with-most-water/?envType=problem-list-v2&envId=array'

'''
This problem states that we have to find the biggest water container in the given array. this basically means that the value at index 
is height and index difference is width. we have to find the two indexes whose values form the biggest water holding container, such 
that ther water is not overflown from the small edge.

we took two pointer approach for this to track left and right indexes and traversing from both ends of array and gradually shrinking 
the container size from either end according to the logic which gives us biggest container.
'''



class Solution(object):
    def maxArea(self, height):
        l, r = 0, len(height)-1         # left and right pointer
        best = 0                        # to keep store the size of biggest container  
        while l < r:
            width = r - l               # index difference to calculate the width
            h = min(height[l], height[r])   # minimum of the height values to satisfy overflow contraints
            best = max(best, width * h)     # maximum of 'best' and 'width * h' gives new best.
            
            if height[l] < height[r]:       # increment left pointer
                l += 1
            else:                           # else decrement right pointer
                r -= 1
            
        return best                     # return the max size of container.
    
Result = Solution()
print(Result.maxArea([1,8,9,2,15,9,4,8]))