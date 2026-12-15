# LEETCODE PROBLEM - 3
# LONGEST NON REPEATING SUBSTRING
# PROBLEM LINK - 'https://leetcode.com/problems/longest-substring-without-repeating-characters/description/'

# this problem is best solved using sliding window approach, so here we will take starting index of string 
# as starting of the window, increase the size of window and best until repeated chars are found, in that case
# slide the left of window and continue to a shift the right side. this will eventually give the longest substring size.

def longest_Substring(s):
    last = {} # seen characters
    left = 0  # starting left index of window
    best = 0  # initial size of longest substring
    for right, char in enumerate(s):  # using enumerate to get index value pair
        if char in last and last[char] >= left:    # if char is seen and char current index is greater than left of window then,
            left = last[char] + 1    # left index will be old left of window + 1 (shift the window by 1)
        last[char] = right       # right of window will be current index
        if right - left + 1 > best:   # if the length of current substring is greater then this will be greatest length.
            best = right - left + 1
        print(s[left:right+1])  # this line is to check each iteration's output (for debugging)
    return best
        
longest_Substring('abcdaffgacbndh')