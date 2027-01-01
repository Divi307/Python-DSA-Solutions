# LEETCODE PROBLEM 704
# BINARY SEARCH
# PROBLEM LINK - 'https://leetcode.com/problems/binary-search/description/'

'''
We have to implement binary search here. so the algorithm works on sorted list and says that take min index of array and max index of array
then find mid point and verify in which split part the target comes in, then update new min and max and find new mid and repeat the process until
the element is at the mid. return mid. if element is not found at last possible index then return '-1' which means target not found.
'''


class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        min, max = 0, len(nums)-1
        while min <= max:
            mid = max - (max-min)//2  # find mid
            if nums[mid] == target:     # target is at mid
                return mid
            elif target < nums[mid]:    # target is smaller than mid so update the max = mid - 1 (ignore the currenty mid index cause it already searched and didnt matched the target)
                max = mid - 1
            else:                       # target is greater than mid so update the min = mid + 1 (ignore the currenty mid index cause it already searched and didnt matched the target)
                min = mid + 1 
        return -1  # target not found return -1
    
# test
result = Solution()
print(result.search([-1,0,3,5,9,12], target = 9))