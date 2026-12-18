class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1
            target = -nums[i]
            print(target)

            while left < right:
                curr = nums[left] + nums[right]

                if target == curr:
                    temp = [-target, nums[left], nums[right]]

                    if temp not in result:
                        result.append(temp)
                    left += 1
                    right -= 1
                elif target > curr:
                    left += 1
                else:
                    right -= 1

        return result
