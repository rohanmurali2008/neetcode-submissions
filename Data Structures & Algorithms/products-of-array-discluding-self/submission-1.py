class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        list1 = []
        def product(i):
            product = 1
            for j in range(len(nums)):
                if (j != i):
                    product *= nums[j]
            return product
        for i in range(len(nums)):
            list1.append(product(i))
        return list1




        