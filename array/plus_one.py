# LEETCODE PROBLEM 66
# PLUS ONE
# PROBLEM LINK - 'https://leetcode.com/problems/plus-one/description/?envType=problem-list-v2&envId=array'

# we are given an array which resembles a large number.
# array's each element is a single digit of large array.
# starting from left to right. Our task is to add 1 to the large number,
# such that each element inside array should be one and the large number
# should be plus one.
# example number = 12543, array will be [1,2,5,4,3] and number + 1 will be [1,2,5,4,4]
# example2, number = 1,2,5,9, array = [1,2,5,9], number + 1 will be [1,2,6,0]


def plus_one(digits):
    i = len(digits)-1 # taking the largest index cause we need to iterate from right to left.
    
    while i >= 0:
        if digits[i] < 9: # simply add if value is less than 9 
            digits[i] += 1
            return digits # return it with no regrets.
    
        digits[i] = 0 # set value to 0 because 9 + 1 will be 10.
        i -= 1 # decrement i to see left adjacent value.
    
    # return [1] + digits incase if digit was 999. this will only return in that condition.
    return [1] + digits 


# this solution provides the worst case time complexity of O(n).
# i got this solution after some trial and errors and this one is best so far.
