# LEETCODE PROBLEM 74
# SEARCH 2D MATRIX
# PROBLEM LINK - 'https://leetcode.com/problems/search-a-2d-matrix/'
    
'''
We have to perform binary search to preserve time complexity in O(log(m+n)). so we will calculate total elements in matrix
using rows * cols - 1. rows will be len(matrix) and cols will be len(matrix[0]). so the value at mid will be calculated by
num = matrix[row][col] where row = mid // cols, and col = mid % cols. then we compare num with target just like ordinary binary search.
the only difference is 'num' is value at 'mid' and 'mid' is holding the index of 'mid'.
'''



class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        rows, cols = len(matrix) , len(matrix[0])   # rows and cols for calculating mid value
        min, max = 0, rows * cols - 1               # min and max for calculating mid
        while min <= max:
            mid = (min + max)//2                    # mid
            num = matrix[mid // cols][mid % cols]   # mid value
            if target == num:                       # if num == target, this means target is in the matrix so return true
                return True
            elif target > num:                      # if target is greater than mid, then update the min = mid + 1 so search ahead of current mid
                min = mid + 1
            else:                                   # if target is smaller than max, then update the max = mid - 1 so search behind of current mid
                max = mid - 1
        return False                                # return false if target is not in matrix
    
# test
result = Solution()
print(result.searchMatrix([[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3))
