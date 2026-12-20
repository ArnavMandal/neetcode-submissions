class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        out = []

        nums.sort()
        # ok so lets use 2 ptrs for this, if we put
        # one at the beginning and one at the end, then we can 
        # use cur numner and then find unique nums that make it = to 0
        
        for i in range(0, len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, len(nums) - 1
            while l < r:
                if nums[i] + nums[l] + nums[r] > 0:
                # here the right is too big, so move r left
                    r -= 1
                elif nums[i] + nums[l] + nums[r] < 0:
                # here left too big, so move l right
                    l += 1
                elif nums[i] + nums[l] + nums[r] == 0:
                    out.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l+=1
                    while l < r and nums[r] == nums[r+1]:
                        r-=1
        return out