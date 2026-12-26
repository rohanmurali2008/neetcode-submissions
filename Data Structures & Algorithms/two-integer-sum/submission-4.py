class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num = sorted(nums)
        l = 0
        r = len(nums) -1
        while l < r :
            if(num[l] + num[r] == target):
                i = nums.index(num[l])
                j = nums.index(num[r], i + 1) if num[l] == num[r] else nums.index(num[r])
                return sorted([i, j])
            elif(num[l] + num[r] > target):
                r-=1
            else:
                l+=1