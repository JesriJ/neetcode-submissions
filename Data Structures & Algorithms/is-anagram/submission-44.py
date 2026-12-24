class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        # sChars = {}
        # tChars = {}

        # for i in range(len(s)):
        #     sChars[s[i]] = 1 + sChars.get(s[i], 0)
        #     tChars[t[i]] = 1 + tChars.get(t[i], 0)
        
        # return sChars == tChars

        sChars, tChars = [0] * 26, [0] * 26

        for i in range(len(s)):
            sChars[ord(s[i])-ord('a')] += 1
            tChars[ord(t[i])-ord('a')] += 1
        
        return sChars == tChars

