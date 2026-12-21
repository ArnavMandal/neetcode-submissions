class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
    # ok so for this one, i would make a set of seen letters and
    # as we increase the window we would see if the cur letter is in seen
        seen = set()
        leng = 0

        l, r = 0, 0
        cur = 0
        while r < len(s):

            if s[r] not in seen:
                seen.add(s[r])
                cur += 1
                r +=1
                leng = max(cur, leng)
            else:
                while s[r] in seen:
                    seen.remove(s[l])
                    l+=1
                    cur -= 1
        return leng