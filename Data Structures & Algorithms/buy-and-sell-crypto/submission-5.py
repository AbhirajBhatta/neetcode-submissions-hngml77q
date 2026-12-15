class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        minL = prices[0]

        for i in prices:
            cur = i - minL
            if i < minL:
                minL = i
            if cur > profit:
                profit = cur
        return profit

