class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s1 = ''.join(char for char in s if char.isalnum())
        
        for i in range(len(s1) // 2):  
            if s1[i] != s1[len(s1) - 1 - i]:
                return False
                
        return True

        