class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        l = 0
        m =0
        for i in nums:
            if i ==0:
                l = max(l,m)
                m=0
            else:
                m+=1
        return max(l,m)







            



        