class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # dict because we need the indices too
        seen = {}

        for i, num in enumerate(nums):
            needed = target - num
            if needed in seen:
                return [seen.get(needed), i]
            else:
                seen[num] = i