# Leet code problem 26
# remove duplicates from sorted array
# Problem link - 'https://leetcode.com/problems/remove-duplicates-from-sorted-array/description/?envType=problem-list-v2&envId=array'

def remove_duplicates(nums):
    if not nums:
        return 0        # hence we need to return distinct elements count so 
                        # this will give 0 if nums is empty (edge case).
    
    k = 1   # k = 1 because we need to compare two values and bring distinct elements
            # ahead of other duplicates. (as per solution need)
    for i in range(1,len(nums)):
        if nums[i] != nums[k-1]: # compare values of index i and k-1 (in case duplicates exist skip them from comparision).
            nums[k] = nums[i]   # insert distinct elements from index 0 and so on.
            k += 1
    return k



# solution of this problem is kind of confusing where we use ther k-1 logic. it is done to
# compare the current i index with index before it k-1. and incase the 'if' block is not 
# executed then the k value is not incremented and uniques are inserted at proper indexes
# that means at first. for example [0,1,2,3,4,0,0,1,3,4,4] like this.
# this solution also uses two pointer approach so time complexity will be O(n).