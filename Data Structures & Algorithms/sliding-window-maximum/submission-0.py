class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        i = 0
        j = k
        list1 = []
        while j <= len(nums):
            list1.append(max(nums[i:j]))
            i+=1
            j+=1
        return list1

        