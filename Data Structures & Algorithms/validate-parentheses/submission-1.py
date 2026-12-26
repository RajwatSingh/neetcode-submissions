class Solution:
    def isValid(self, s: str) -> bool:
        brackets = []
        opening = '([{'

        for b in s:
            if b in opening:
                brackets.append(b)
            else:
                if brackets == []:
                    return False
                    
                top = brackets.pop()

                if b == ')' and top != '(':
                    return False 
                if b == '}' and top != '{':
                    return False
                if b == ']' and top != '[':
                    return False 
            
        return brackets == []
