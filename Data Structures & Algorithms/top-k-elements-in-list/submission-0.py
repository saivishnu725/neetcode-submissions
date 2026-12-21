class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for num, count in freq.items():
            result = sorted(
                freq, key=freq.get, reverse=True
            )  # reverse for descending; key=freq.get to use that fn for the order
        return result[0:k]