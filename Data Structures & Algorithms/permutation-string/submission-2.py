class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        counter = {}
        temp = {}
        start = 0

        for s in s1:
            counter[s] = 1 + counter.get(s, 0)

        for index, i in enumerate(s2):
            if i in counter:
                temp[i] = 1 + temp.get(i, 0)

                while start < index and counter[i] < temp[i]:
                    temp[s2[start]] -= 1
                    
                    if temp[s2[start]] == 0:
                        del temp[s2[start]]

                    start += 1

                if temp == counter:
                    return True
            else:
                temp = {}
                start = index + 1
                
        return False
