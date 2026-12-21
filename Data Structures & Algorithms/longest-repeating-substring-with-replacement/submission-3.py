class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # ok so at the window we can track char frequency 
        # with a map, and then we can see if the highest freq + k
        # is < window size at any iteration?

        from collections import defaultdict

        freq = defaultdict(int)

        maxw = 0
        l, r = 0, 0

        while r < len(s):
            freq[s[r]] += 1

            while max(freq.values()) + k < r - l + 1:
                freq[s[l]] -= 1
                l += 1
            maxw = max(maxw, r - l + 1)
            r += 1
        return maxw
