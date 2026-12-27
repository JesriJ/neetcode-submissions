class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        l, r = 0, len(s)-1

        while l < r:
            while self.isNotAlpha(s[l]) and l<r:
                l += 1
            while self.isNotAlpha(s[r]) and l<r:
                r -= 1
            
            if s[l].lower() != s[r].lower():
                return False
            
            l += 1
            r -= 1
        
        return True
            

        
    def isNotAlpha(self, c: str) -> bool:

        if (ord("A") <= ord(c) <= ord("Z") 
        or ord("a") <= ord(c) <= ord("z")
        or ord("0") <= ord(c) <= ord("9")):
            return False
        
        return True

