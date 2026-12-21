class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix = [1] * len(nums)
        # suffix = [1] * len(nums)
        result = [1] * len(nums)
        product = 1

        for i in range(len(nums)):
            # prefix[i] = product
            result[i] = product
            product *= nums[i]

        product = 1
        for i in range(len(nums) - 1, -1, -1):
            # suffix[i] = product
            result[i] *= product
            product *= nums[i]

        # final = [1] * len(nums)
        # for i in range(len(nums)):
        #     final[i] = prefix[i] * suffix[i]
        # return final

        return result
