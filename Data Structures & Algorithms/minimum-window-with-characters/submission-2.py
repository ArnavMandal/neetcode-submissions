class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # ok so what  if we have a sliding window and a map saying the freq of t (required)
        # and then a map of freq of window. at each idx we check if the conditon is met, and once it is
        # we track l and r idx. then we can shorten the window and check if th3e condidion isnt met
        # if it isnt, we add more letters.

        if len(t) > len(s):
            return ""
        if t == s:
            return t
        
        from collections import defaultdict
        out = [-1, -1]
        outlen = 99999999
        needed = defaultdict(int)
        window = defaultdict(int)
        for ch in t:
            needed[ch] += 1
            window[ch] = 0
        have, req = 0, len(needed)
        l = 0
        
        for r in range(0, len(s)):
            if s[r] in needed:
                window[s[r]] += 1
                if window[s[r]] == needed[s[r]]:
                    have += 1
            
            while have == req:
                if r - l + 1 < outlen:
                    out[0], out[1] = l, r
                    outlen = r - l + 1
                if s[l] in needed:
                    window[s[l]] -= 1
                    if window[s[l]] < needed[s[l]]:
                        have -= 1
                l += 1
        if outlen == 99999999:
            return ""
        else:
            return s[out[0]:out[1] + 1]
            