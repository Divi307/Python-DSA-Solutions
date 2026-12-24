# LEETCODE 125 
# VALID PALINDROME
# PROBLEM LINK - 'https://leetcode.com/problems/valid-palindrome/description/?envType=problem-list-v2&envId=string'

# We have to return true or false on the basis of the input string is palindrome or not.
# example - '  St,.:rirt   S :' should be considered equal to 'strirts'. so the output must be true.
# we are taking new variable 'result' consisting of chars that are only alphanumeric and ignores empty spaces 
# or anything that is not alphanumeric like : ; . , ~ ` etc. 
# Then we compare if result is equal to its reverse and return true or false.

class Solution(object):
    def isPalindrome(self, s):
        result = ''.join(c.lower() for c in s if c.isalnum())
        print(result)
        if result == result[::-1]:
            return True
        else:
            return False
        
        
strExample = Solution()
print(strExample.isPalindrome('   stri;Sd,i:rts   ')) #false
print(strExample.isPalindrome('   stri;S,i:rts   ')) #true
