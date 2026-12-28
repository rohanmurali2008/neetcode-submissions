class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        list1 = []
        def product(i):
            product = 1
            for j in nums:
                if (j != i):
                    product *= j
            return product
        for i in nums:
            list1.append(product(i))
        return list1




        