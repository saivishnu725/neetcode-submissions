class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        sufix = [1] * len(nums)
        product = 1

        for i in range(len(nums)):
            prefix[i] = product
            product *= nums[i]

        product = 1
        for i in range(len(nums) - 1, -1, -1):
            sufix[i] = product
            product *= nums[i]

        final = [1] * len(nums)

        for i in range(len(nums)):
            final[i] = prefix[i] * sufix[i]

        return final
