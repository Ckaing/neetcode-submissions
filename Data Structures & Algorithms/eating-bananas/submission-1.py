class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def eat(k) -> int:
            h = 0
            for pile in piles:
                h += (pile + k -1) // k
            return h

        l, r = 1, max(piles)
        bestk = r

        while l <= r:
            mid = l + ((r-l) // 2)
            hours = eat(mid)
            if hours > h:
                l = mid + 1
            else:
                bestK = mid
                r = mid -1 
        return bestK




        