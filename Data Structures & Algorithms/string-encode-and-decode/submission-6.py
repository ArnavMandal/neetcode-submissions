class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""
        # ok so for this one we can use a length based encoding,
        # we can use a char like \# and then the len of each entry before the acc word, and then put it all in one str
        for s in strs:
            out += str(len(s)) + "$" + s
        return out
    def decode(self, s: str) -> List[str]:
        # we can decode by looking at the len of the entry and skipping
        # the delim char. we dont know if the len is single digit, so 
        # we use another ptr to determine that. we extract the length   
        # and then add the number, then push foward that many idx

        out = []
        i = 0 
        while i < len(s):
            j = i
            while s[j] != "$":
                j += 1
            # found len
            strlen = int(s[i:j])
            out.append(s[j+1:j+strlen+1])
            # next number
            i = j+strlen+1
        return out