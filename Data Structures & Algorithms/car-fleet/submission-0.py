class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        n = len(position)
        svArray = list()
        for i in range(n):
            svArray.append((position[i], speed[i]))

        svArray.sort(reverse=True)
        stack = list()

        for pos, spd in svArray:
            timeToTarget = (target - pos) / spd
            if not stack or timeToTarget > stack[-1]:
                stack.append(timeToTarget)
        
        return len(stack)