class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        res = [0] * len(nums)
        suff = [0] * len(nums)
        pre = [0] * len(nums)

        pre[0] = suff[-1] = 1

        for i in range(1, len(nums)):
            pre[i] = pre[i - 1] * nums[i - 1]

        for i in range(len(nums) - 2, -1, -1):
            suff[i] = suff[i + 1] * nums[i + 1]

        for i in range(len(nums)):
            res[i] = pre[i] * suff[i]

        return res