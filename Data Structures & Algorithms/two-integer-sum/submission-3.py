class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counter = {}

        for i in range(len(nums)):
            diff = target - nums[i]

            if diff in counter:
                return [counter[diff], i]
            
            counter[nums[i]] = i
        return []