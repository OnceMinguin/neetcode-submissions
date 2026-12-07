class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximum = 0
        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                profit = prices[j] - prices[i]
                if maximum < profit:
                    maximum = profit
        return maximum
        # Brute force perform profit calculation for each pair of days of purcahsing, selling by taking different of price at day sold and price at day purchased