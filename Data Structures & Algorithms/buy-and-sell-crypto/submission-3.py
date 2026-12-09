class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min = -1
        bestDif = 0
        for i in prices:
            if min == -1:
                min = i
            if i > min:
                dif = i - min
                if dif > bestDif:
                    bestDif = dif
            else:
                min = i
        return bestDif