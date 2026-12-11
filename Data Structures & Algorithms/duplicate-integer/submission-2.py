class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupeTracker = set()

        for i in nums:
            if i in dupeTracker:
                return True

            dupeTracker.add(i)
        
        return False