class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {'[': ']', '{':'}', '(':')'}
        for ch in s:
            if ch in pairs:
                stack.append(ch)
            else:
                if len(stack) == 0:
                    return False
                elem = stack.pop()
                if pairs[elem] != ch:
                    return False
            
        return len(stack) == 0

        