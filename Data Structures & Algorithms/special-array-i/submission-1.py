class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        l = 0
        if(len(nums) == 1):
            return True
        for i in range(len(nums)-1):
            if(nums[l]%2 ==0 and nums[l+1] % 2 ==0 ):
                return False
            elif(nums[l]%2!=0 and nums[l+1] %2!= 0):
                return False
            l+=1
        return True


        