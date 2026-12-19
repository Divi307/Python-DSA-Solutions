# LEETCODE PROBLEM 28
# INDEX OF FIRST OCCURENCE OF SUBSTRING IN A STRING
# PROBLEM LINK - 'https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/description/?envType=problem-list-v2&envId=string'

# the problem says we have to return the index where the substring first occured in a string.
# given example -> haystack = "sadbutsad", needle = "sad"
# we have two string *variables* 'haystack' and 'needle'. we have to compute on strings stored in these variables.  

class Solution(object):
    def strStr(self, haystack, needle):
        if len(haystack) == 0:  # if haystack's length is 0 then return 0
            return 0
        for i in range(len(haystack)-len(needle)+1):
            if haystack[i:i+len(needle)] == needle:    # sliding window concept.
                return i
        return -1  # substring not found
    
# although this problem had a one line solution which i found later,
# and it was.....

# haystack.find(needle)

# suprisingly this gave 0ms runtime speed. however to be honest i came up with the above aproach (it gave 1ms runtime speed).
                


        