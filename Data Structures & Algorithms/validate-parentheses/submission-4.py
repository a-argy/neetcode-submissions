class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for ch in s:
            if ch == '(' or ch == '{' or ch == '[':
                stack.append(ch)
                continue
            if ch == ')' or ch == '}' or ch == ']':
                if not stack:
                    return False
                match = stack.pop()

                if ch == ')':
                    if match !=  '(':
                        return False
                if ch == '}':
                    if match !=  '{':
                        return False
                if ch == ']':
                    if match !=  '[':
                        return False
        
        if not stack:
            return True
        else:
            return False      


        