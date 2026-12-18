class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mimi = float('inf')
        max_profit = 0

        for price in prices:
            mimi = min(price, mimi)
            max_profit = max(max_profit, price - mimi)

        return max_profit

        