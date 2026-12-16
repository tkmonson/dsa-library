'''
Clone Graph (#133)

Given a reference of a node in a connected, undirected graph, return a deep
copy (clone) of the graph.
'''

from collections import deque

class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph_dfs(node: Node) -> Node:
    if node is None:
        return None
    clones = {node: Node(node.val)}

    def dfs(curr):
        for nb in curr.neighbors:
            if nb not in clones:
                clones[nb] = Node(nb.val)
                dfs(nb)
            clones[curr].neighbors.append(clones[nb])

    dfs(node)
    return clones[node]


def clone_graph_bfs(node: Node) -> Node:
    if node is None:
        return None
    clones = {node: Node(node.val)}
    queue = deque([node])

    while queue:
        curr = queue.popleft()
        for nb in curr.neighbors:
            if nb not in clones:
                clones[nb] = Node(nb.val)
                queue.append(nb)
            clones[curr].neighbors.append(clones[nb])

    return clones[node]

'''
This problem involves traversing a graph, which can be done in a DFS or BFS
manner. At each node, you consider all neighbors via all outgoing edges from
that node. Doing this for all nodes, you will cover all edges in both
directions, which is what you need to clone the graph.

If a neighbor hasn't been cloned yet, do so. Regardless, make a connection
between the current clone and the neighbor clone. It will necessarily be the
first time this edge is explored in this direction.

You need a map between original nodes and clones. This will tell you which
nodes still need to be cloned (visited set) and it will give you direct access
to clones, so you can connect them while traversing the original graph (lookup
table).
'''

