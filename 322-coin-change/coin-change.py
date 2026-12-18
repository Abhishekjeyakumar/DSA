class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        row = len(coins)
        col = amount + 1
        dp = [[0] * col for _ in range(row)]
        for j in range(amount+1):
            if j % coins[0] == 0:
                dp[0][j] = j // coins[0]
            else:
                dp[0][j] = float('inf')
        for i in range(1, row):
            for j in range(amount + 1):
                nottake = dp[i-1][j]
                take = float('inf')
                if coins[i] <= j:
                    take = 1 + dp[i][j - coins[i]]
                dp[i][j] = min(take,nottake)
        ans = dp[row-1][amount]
        if ans == float('inf'):
            return -1
        return ans


          
