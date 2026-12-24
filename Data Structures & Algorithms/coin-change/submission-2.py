class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {amount : 0}
        def dfs(curr):
            if curr in memo:
                return memo[curr]
            elif curr > amount:
                return -1
            best = -1
            for coin in coins:
                res = dfs(curr + coin)
                if res != -1 and (best == -1 or res < best):
                    best = res
            if best != -1:
                memo[curr] = best + 1
            else:
                memo[curr] = best
            return memo[curr]
        return dfs(0)