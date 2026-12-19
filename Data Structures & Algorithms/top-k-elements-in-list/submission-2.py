class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       # ok so i want to make a freq map to store all amt of 
       # numbers, and then with that I will make bucket array
       # with the index rep the frequency 

        from collections import defaultdict
        ct = defaultdict(int)
        count = 0
        out = []
        for n in nums:
            ct[n] += 1
        
        bucket = [[] for _ in range(len(nums) + 1)]

        for num, freq in ct.items():
            bucket[freq].append(num)
        
        for j in range(len(bucket) - 1, -1, -1):
            if len(bucket[j]) == 0:
                continue
            for n in bucket[j]:
                out.append(n)
                count += 1
            if count == k:
                return out

        
