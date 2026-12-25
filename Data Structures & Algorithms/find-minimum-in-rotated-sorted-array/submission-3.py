class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r = 0, len(nums) - 1
        out = nums[l]
        while l <= r:    
            # if arr not rotated
            if nums[l] < nums[r]:
                out = min(out, nums[l])
                break
            mid = (l+r) // 2
            out = min(out, nums[mid])
            if nums[mid] >= nums[l]:
                # left part is sorted
                # so pivot is on right side
                l = mid + 1
            else:
                # right is sorted
                # so pivot is on left side
                r = mid - 1
        return out