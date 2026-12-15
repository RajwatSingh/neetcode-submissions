class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        suffix = 1
        prev = 1

        for i in nums:
            prefix.append(prev)
            prev *= i

        for i in range(len(nums) - 1, -1, -1):
            prefix[i] *= suffix
            suffix *= nums[i]

        return prefix

        