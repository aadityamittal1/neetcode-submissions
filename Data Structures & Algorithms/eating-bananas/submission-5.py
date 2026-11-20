class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxP = max(piles)
        l = 1
        r = maxP
        ans = r
        while l<=r:
            m = l + (r-l)//2
            print('left:',l, 'mid:',m,'right:', r)
            tot = 0
            for pile in piles:
                tot += math.ceil(pile/m)
            print("hours required:", tot)
            if tot <= h:
                ans = m
                r = m - 1
            else:
                l = m + 1
        return ans
            