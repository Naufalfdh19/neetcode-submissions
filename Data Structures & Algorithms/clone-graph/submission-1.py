"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        clones = {}

        def copy_to_clones(node):   
            if not node:
                return

            new_node = Node(node.val)

            clones[node.val] = new_node
        
            for neighbor in node.neighbors:
                if neighbor.val not in clones:
                    copy_to_clones(neighbor)

        copy_to_clones(node)

        seen = set()
        def make_a_clones(node):
            if not node:
                return

            new_node = clones[node.val]
            seen.add(node.val)

            for neighbor in node.neighbors:
                new_neighbor = clones[neighbor.val]
                new_node.neighbors.append(new_neighbor)
                if neighbor.val not in seen:
                    make_a_clones(neighbor)

            return new_node

        return make_a_clones(node)











