class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        low = prices[0]
        ans = 0

        for x in prices:
            if x < low:
                low = x
            diff = x-low
            ans = max(diff,ans)
        
        return ans
                
        