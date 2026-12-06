class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxp=0
        maxBuy=prices[0]

        for sell in prices:
            if sell<maxBuy:
                maxBuy=sell
            maxp=max(maxp,sell-maxBuy)

        return maxp