class Solution:
    def search(self, nums: List[int], target: int) -> int:
       # we need to do binary search on this
       # but main thing is to find the pivot pt
       # if l < mid then left is sorted
       # if mid < r then right is sorted
       # we can do l <= target <= mid to see if its in correct section

        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if target == nums[mid]:
                return mid
            if nums[l] <= nums[mid]:
                # we r in the left sorted place
                if target < nums[l] or target > nums[mid]:
                    l = mid + 1
                    # we cut it to the right side

                else:
                    r = mid - 1
            else:
                # we r in right sorted place
                if target < nums[mid] or target > nums[r]:
                    r = mid - 1
                else: 
                    l = mid + 1
        return -1        
                
