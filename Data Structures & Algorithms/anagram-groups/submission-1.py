class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        neutralizer = ord('a')
        tracker = defaultdict(list)

        for i in strs:
            arr = [0] * 26

            for j in i:
                arr[ord(j) - neutralizer] += 1
            
            tracker[tuple(arr)].append(i)

        return list(tracker.values())