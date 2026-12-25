class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # map course to list of its prereqs
        res = []
        preMap = defaultdict(list)
        for course, pre in prerequisites:
            preMap[course].append(pre)
        
        #visited courses in current dfs path
        visited = set()
        taken = set()
        def dfs(curr):
            if curr in visited:
                return False
            if preMap[curr] == []:
                if curr not in taken:
                    res.append(curr)
                    taken.add(curr)
                return True
            visited.add(curr)
            for pre in preMap[curr]:
                if not dfs(pre): return False
            preMap[curr] = []
            if curr not in taken:
                res.append(curr)
                taken.add(curr)
            visited.remove(curr)
            return True
        
        for i in range(numCourses):
            if not dfs(i): return []
        return res