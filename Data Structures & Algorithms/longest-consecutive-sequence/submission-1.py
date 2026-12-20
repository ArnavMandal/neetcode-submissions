class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        seen = set(nums)
        maxlen = 1

        for n in seen:
            cur = n
            curlen = 1
            if cur - 1 not in seen:
                # start of sequence
                while cur + 1 in seen:
                    curlen += 1
                    cur += 1
                maxlen = max(curlen, maxlen)
            
        return maxlen


