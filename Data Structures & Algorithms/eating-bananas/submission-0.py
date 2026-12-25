class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # ok so lets do binary search on the answer arr of 1 -> max(piles) bc we know for sure that the k being the max will be sufficent, and we can do search from there to see the min 
        import math
        out = max(piles)
        l, r = 1, max(piles)

        while l <= r:
            mid = (l + r) // 2
            tot = 0
            for i in range(0, len(piles)):
                # we need to do ceiling division
                tot += math.ceil(piles[i] / mid)
            if (tot <= h):
                out = min(mid, out)
                # now we search left to see even smaller nums
                r = mid - 1
            else:
                l = mid + 1
        return out 

        

