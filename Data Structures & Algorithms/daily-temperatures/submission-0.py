class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []
        for i, temp in enumerate(temperatures):
            while len(stack) > 0 and stack[-1][1] < temp:
                elem = stack.pop()
                result[elem[0]] = i - elem[0]
            stack.append((i, temp))

        return result








        