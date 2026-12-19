class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        curr = prices[0]

        for i in prices[1:]:
            profit = i - curr

            if profit > maxProfit:
                maxProfit = profit
            elif i < curr:
                curr = i
        
        return maxProfit
