# class Solution:
#     def isValid(self, s: str) -> bool:
#         stack = []
#         for ch in s:
#             if ch == '(' or ch == '{' or ch == '[':
#                 stack.append(ch)
#                 continue
#             if ch == ')' or ch == '}' or ch == ']':
#                 if not stack:
#                     return False
#                 match = stack.pop()

#                 if ch == ')':
#                     if match !=  '(':
#                         return False
#                 if ch == '}':
#                     if match !=  '{':
#                         return False
#                 if ch == ']':
#                     if match !=  '[':
#                         return False
        
#         if not stack:
#             return True
#         else:
#             return False      
class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "}": "{", "]": "["}
        stack = []
        for ch in s:
            if ch in pairs:                              # a closer
                if not stack or stack.pop() != pairs[ch]:
                    return False
            else:                                        # an opener
                stack.append(ch)
        return not stack

        