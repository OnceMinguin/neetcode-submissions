class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        maximum = 0
        for i in range(len(prices)):
            if prices[i] < min_price:
                min_price = prices[i]
            profit = prices[i] - min_price
            if maximum < profit:
                maximum = profit
        return maximum
        # Brute force perform profit calculation for each pair of days of purcahsing, selling by taking different of price at day sold and price at day purchased