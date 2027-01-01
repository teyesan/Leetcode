class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        needed = {}

        for i, num in enumerate(nums):
            if num in needed:
                return [needed[num], i]
            needed[target - num] = i

        return None