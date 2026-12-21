class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # here lets use 2 pointers and calc the area 
        # with dist of both nums and the min height
        # lets track the max
        # our changing cond is seeing which hegiht left or right
        # is higher, and then we move the other one accordingly
        # if its the same, we just move left (doesnt matter)
        maxa = 0

        l, r = 0, len(heights) - 1

        while l < r:
            a = (r - l) * min(heights[l], heights[r])
            if heights[l] > heights[r]:
                r -= 1
            elif heights[r] > heights[l]:
                l += 1
            else:
                l += 1

            maxa = max(maxa, a)
        return maxa