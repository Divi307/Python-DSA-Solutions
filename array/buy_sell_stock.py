# LEETCODE PROBLEM 121
# BEST TIME TO BUY AND SELL STOCK
# PROBLEM LINK - 'https://leetcode.com/problems/best-time-to-buy-and-sell-stock/?envType=problem-list-v2&envId=array'

class Solution:
    def buySell(self, prices):
        min_val = prices[0]
        best = 0
        for i in prices:  
            min_val = min(min_val, i)  # one pass while keeping minimum
            best = max(best, i - min_val)   # maximum of current best and the difference between min_val and current item (i)
        return best

result = Solution()
print(result.buySell([7,6,4,2,1]))