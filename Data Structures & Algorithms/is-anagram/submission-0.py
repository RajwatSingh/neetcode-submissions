class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_dict = {}
        t_dict = {}
        
        for i in range(len(t)):
            s_dict[s[i]] = s_dict[s[i]] + 1 if s[i] in s_dict else 0
            t_dict[t[i]] = t_dict[t[i]] + 1 if t[i] in t_dict else 0

        return s_dict == t_dict