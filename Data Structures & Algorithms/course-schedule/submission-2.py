class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # map every course to a its prereq list
        preMap = {i:[] for i in range(numCourses)}
        for a, b in prerequisites:
            preMap[a].append(b)
        
        # visit set is all course along the curr dfs path
        visitSet = set()
        def dfs(curr):
            if curr in visitSet:
                return False
            if preMap[curr] == []:
                return True
            visitSet.add(curr)
            for pre in preMap[curr]:
                if not dfs(pre): return False
            visitSet.remove(curr)
            preMap[curr] = []
            return True
        for i in range(numCourses):
            if not dfs(i): return False

        return True




"""
[0, 1] [1, 2] [2, 0]
"""