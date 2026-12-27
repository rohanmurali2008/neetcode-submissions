class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        count = 0
        if t in s:
            return 0
        for i in t:
            if i not in s :
                count +=1
        if (len(s) > len(t)):
            return count
        
            