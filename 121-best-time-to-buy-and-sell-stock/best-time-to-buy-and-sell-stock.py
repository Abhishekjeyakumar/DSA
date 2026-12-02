class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mini = prices[0]
        maxi = 0 
        l = len(prices)
        for i in range(l):
            cost = prices[i] - mini
            maxi = max(maxi,cost)
            mini = min(mini,prices[i])
        return maxi
        