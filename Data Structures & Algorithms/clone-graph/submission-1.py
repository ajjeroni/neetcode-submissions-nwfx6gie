"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return node

        oldToNew = {}
        oldToNew[node] = Node(node.val)

        dq = deque()
        dq.append(node)

        while dq:
            for _ in range(len(dq)):
                curr = dq.popleft()

                for nei in curr.neighbors:
                    if nei not in oldToNew:
                        oldToNew[nei] = Node(nei.val)
                        dq.append(nei)

                    oldToNew[curr].neighbors.append(oldToNew[nei])
                    
                        
        return oldToNew[node]
            


            







        