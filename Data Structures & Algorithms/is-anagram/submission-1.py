class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1 # if the word is an anagram, after checking, count will be empty. I.E [0]

        for val in count:
            if val != 0:
                return False
        return True        
