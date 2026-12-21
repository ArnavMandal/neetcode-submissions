class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # ok so we need to do 2 ptr, and we need to take 
        # a fixed idx and a try combs until it works
        # there can be multiple combs for 1 fixed idx
        # but no duplicates, lets do l < i < r to ensure
        # no reused duplicates
        # and for mult combs we need to watch out for dups there too

        out = []
        nums.sort()
        for i in range(0, len(nums)):
            # first dup check: if the fixed is same as before
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, len(nums) - 1

            while l < r:
                cur = nums[i] + nums[l] + nums[r]
                if cur > 0:
                    # too pos, we move right back
                    r -= 1
                if cur < 0:
                    l += 1
                    # too neg, we move left back
                if cur == 0:
                    out.append([nums[i], nums[l], nums[r]])
                    # here is to watch for the dup pointers
                    l += 1
                    r -= 1 
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
        return out
                