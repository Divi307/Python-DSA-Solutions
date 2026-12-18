# LEETCODE PROBLEM 88
# MERGE SORTED ARRAY
# PROBLEM LINK - 'https://leetcode.com/problems/merge-sorted-array/description/?envType=problem-list-v2&envId=array'

class Solution(object):
    def merge(self, nums1, m, nums2, n):
        
# we will take 3 pointers (one to track max index of nums1, second for nums2, third for max length of merged array).
# also here p1 and p2 holds max length of what to merge from nums1 and nums2. and p3 will be combined lengths of these.

        p1, p2, p3 = m - 1, n - 1, m + n - 1   
        
        # here by last element i mean of element which will be considered in merging (this is what m and n defines).
        
        while n >= 0:                                    # while n is not negetive
            if m >= 0 and nums1[p1] > nums2[p2]:         # if m is also non negetive and last element of nums1 is greater than last element of nums2
                nums1[p3] = nums1[p1]                    # then change the last element of merged array to which one is greater (filling in descending order).
                p1 -= 1                                  # decrement p1 for next iterations
            else:                                        # execute this block is last element of nums 2 is greater than last element of nums1
                nums1[p3] = nums2[p2]                    # change last index of merged array with last element of nums2
                p2 -= 1                                  # decrement p2 or next iterations
            p3 -= 1                                      # only one of if or else block will be executed, so now decrement p3 fo replace on another index (p3-1).
            
# this algo is confusing but if we think about it on pen and paper then it's easy. (took me 3hrs btw lol).