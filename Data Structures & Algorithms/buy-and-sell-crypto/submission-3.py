class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        l = 0
        r = 0
        while r < len(prices):
            profit = prices[r] - prices[l]
            print(l, r, profit)
            max_profit = max(profit, max_profit)
            if profit < 0:
                l += 1
                if l > r:
                    r = l + 1
            else:
                r += 1

        return max_profit
            
