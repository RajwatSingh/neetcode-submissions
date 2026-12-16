class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        res = 0

        for i in nums_set:
            if i - 1 not in nums_set:
                temp = 1
                curr = i

                while True:
                    if (curr+1) not in nums_set:
                        break

                    temp = temp + 1
                    curr = curr + 1
                
                res = max(temp, res)
        
        return res