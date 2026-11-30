class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currBuy = float('inf')

        maxProfit = 0
        
        for price in prices:
            if price < currBuy:
                currBuy = price
            
            profit = price - currBuy
            maxProfit = max(maxProfit, profit)
        
        return maxProfit


