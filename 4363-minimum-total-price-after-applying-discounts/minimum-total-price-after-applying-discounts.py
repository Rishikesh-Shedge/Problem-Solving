class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        prices.sort(reverse=True)
        discounts.sort(reverse=True)
        i=0 
        j=0 
        suum=0
        while i<len(prices) and j<len(discounts):
            suum+=(prices[i]*(100-discounts[j]))/100
            i+=1 
            j+=1 
        if len(prices)>len(discounts):
            suum+=sum(prices[len(discounts):])
        return suum

        