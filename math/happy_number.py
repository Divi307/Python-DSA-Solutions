# LEETCODE 202
# HAPPY NUMBER
# PROBLEM LINK - 'https://leetcode.com/problems/happy-number/description/'

'''
we have a number n, and we need to return either 'True' or 'False' by checking if the sum of squares of the digits in 
number n is equal to 1. if its equal to 1 then return 'True' else return 'False'. 
'''

class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        seen = set()    # we took a set to keep track of previous n values
        while n != 1:   # while n != 1 is taken becuase we have to return true as soon as n == 1
            if n in seen:   # is repeated value is found then the loop will run forever with no result so return false in this case
                return False
            seen.add(n)  # if value of n is new then add it to set for further checks
            sum = 0      # initialize sum variable as 0 by default for each new n value
            while n > 0:
                sum += (n % 10)**2  # adding last digit square to sum until n = 0
                n = n//10           # update new n value by removing last digit whose square was already added to sum
            n = sum                 # now n = sum (new n value)
        return True    # return true if n = 1
        

# test
result = Solution()
print(result.isHappy(162))
            
        
        