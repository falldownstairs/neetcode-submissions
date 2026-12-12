class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        pairs = sorted([(position[i], speed[i]) for i in range(len(position))])
        for p, s in pairs:
            time = float(target-p)/s
            if not stack or time < stack[-1]:
                stack.append(time)
            else:
                while stack and time >= stack[-1]:
                    stack.pop()
                stack.append(time) 
        return len(stack)

        # pos = [0,1,4,7]
        # speed = [1,,1]
        # stack = [5,2.6]

        8/3
