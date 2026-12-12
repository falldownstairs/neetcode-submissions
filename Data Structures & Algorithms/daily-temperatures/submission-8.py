class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            if len(stack) != 0 and temp > stack[-1][0]:
                while len(stack) > 0 and stack[-1][0] < temp:
                    top = stack.pop()
                    res[top[1]] = i - top[1]
            stack.append((temp, i))
        return res

        # stack = [()]
        # res = [0,1,0,0,0,0,0]