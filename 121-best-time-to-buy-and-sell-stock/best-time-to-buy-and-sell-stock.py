class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maximum , minimum = 0 , prices[0]
        n = len(prices)
        for i in range(1,n):
            cost = prices[i] - minimum
            maximum = max(cost,maximum)
            minimum = min(minimum,prices[i])
        return maximum 
        