class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res, l, mx = 1, 0, 0 
        dupes = {}

        for i in range(len(s)):
            temp = s[i]

            dupes[temp] = dupes.get(temp, 0) + 1
            mx = max(dupes[temp], mx)

            replacements = i - l + 1 - mx

            while replacements > k and l < i:
                dupes[s[l]] -= 1
                l += 1
                replacements = i - l - mx + 1
            
            res = max(i - l + 1, res)
        
        return res