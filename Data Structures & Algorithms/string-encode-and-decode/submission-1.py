class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append("#") # '#' is the delimiter which means a character or symbol used to mark the beginning, end, or boundary between separate pieces of text or data
            res.append(s)
            # appending all of them results in spaces between them in res
        return "".join(res) #combines all the strings inside the list res into one single string with nothing between them

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int (s[i:j])  # s[i:j] = from s[i] to s[j] 
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j
        return res 


