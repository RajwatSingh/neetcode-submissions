class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums) + 1)]
        counter = {}
        result = []

        for i in nums:
            counter[i] = counter.get(i, 0) + 1

        for key, value in counter.items():
            buckets[value].append(key)
        
        for n in buckets[::-1]:
            for i in n:
                result.append(i)
   
                if len(result) == k:
                    return result
            