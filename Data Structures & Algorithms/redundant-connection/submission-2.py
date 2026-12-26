class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        par = [i for i in range(len(edges) + 1)]
        rank = [1 for i in range(len(edges) + 1)]
        def findpar(n1):
            res = n1
            while res != par[res]:
                par[res] = par[par[res]]
                res = par[res]
            return res
        def union(n1, n2):
            par1, par2 = findpar(n1), findpar(n2)
            if par1 == par2:
                return False
            if rank[par1] > rank[par2]:
                rank[par1] += rank[par2]
                par[par2] = par1
            else:
                rank[par2] += rank[par1]
                par[par1] = par2
            return True
        for n1, n2 in edges:
            if not union(n1, n2):
                return [n1, n2]
            
        
