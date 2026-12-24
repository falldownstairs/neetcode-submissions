"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        nodeToCopy = {}
        copyConnections = defaultdict(set)
        def dfs(node):
            if not node:
                return None
            elif node in nodeToCopy:
                return nodeToCopy[node]
            copy = Node(node.val)
            nodeToCopy[node] = copy
            for neighbor in node.neighbors:
                neighborCopy = dfs(neighbor)
                if neighborCopy not in copyConnections[copy]:
                    neighborCopy.neighbors.append(copy)
                    copyConnections[neighborCopy].add(copy)
                    copy.neighbors.append(neighborCopy)
                    copyConnections[copy].add(neighborCopy)
            return copy
        return dfs(node)
