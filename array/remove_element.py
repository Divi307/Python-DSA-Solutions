
# leetcode problem 27 
# Remove Elements from array
# problem link - 'https://leetcode.com/problems/remove-element/?envType=problem-list-v2&envId=array'


def remove_element(nums, val):
    k = 0                       #k will be number of elements which are not equal to val
    for i in range(0,len(nums)):
        if nums[i] != val:      # only elements which are not k must enter this loop
            nums[k] = nums[i]   # this means remove any instance of val from the nums array.
            k += 1   
    return k


# i also tried this without two pointer approach but it will give greater time complexity O(n)square
# so this one is an optimal solution O(n).

