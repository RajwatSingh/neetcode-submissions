class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start = 0
        window = set()
        res = 0
        
        for i in range(len(s)):
            while s[i] in window and start < i:
                window.remove(s[start])
                start += 1
                            
            temp = i - start + 1

            res = max(temp, res)
            window.add(s[i])

        return res 

        