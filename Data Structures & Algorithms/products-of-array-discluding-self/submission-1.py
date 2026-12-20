class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # ok so for this, i guess for each number we can do the prefix sum
        # and suffix sum for a random number in the list

        prefix = [1]
        suffix = [1]

        for n in nums:
            i = prefix[len(prefix) - 1] * n
            prefix.append(i)
        for j in range(len(nums) - 1, -1, -1):
            i = suffix[len(suffix) - 1] * nums[j]
            suffix.append(i)
        suffix = suffix[::-1]

        for i in range(0, len(nums)):
            prefix[i] *= suffix[i + 1]
        return prefix[:len(prefix) - 1]
