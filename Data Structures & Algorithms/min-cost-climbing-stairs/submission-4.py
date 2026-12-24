class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        costSoFar = [0] * (n + 1)
        if n == 2:
            return min(cost)
        for i in range(2, len(cost) + 1):
            costSoFar[i] = min(costSoFar[i - 1] + cost[i - 1], costSoFar[i - 2] + cost[i - 2])
        return costSoFar[-1]