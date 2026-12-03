"""CSC 225 - Graph search starter code. Finish the TODO sections."""
from collections import deque


class Graph:
    def __init__(self):
        # A dictionary: vertex -> list of neighbors
        self.adj = {}

    def add_vertex(self, v):
        # TODO: If v is not already in the dictionary, add v with an empty list.
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v):
        # TODO: Add both vertices (if necessary).
        # TODO: Add v to u's list, unless it is already there.
        # TODO: Add u to v's list, unless it is already there.
        # Assume u != v. The graph is undirected.
        self.add_vertex(u)
        self.add_vertex(v)
        
        if v not in self.adj[u]:
            self.adj[u].append(v)
        if u not in self.adj[v]:
            self.adj[v].append(u)

    def dfs(self, start):
        """Return a DFS visitation list starting at start."""
        visited = set()
        order = []
        stack = [start]

        while stack:
            v = stack.pop()

            if v not in visited:
                visited.add(v)
                order.append(v)

                for neighbor in reversed(self.adj[v]):
                    if neighbor not in visited:
                        stack.append(neighbor)

        return order

    def bfs(self, start):
        """Return a BFS visitation list starting at start."""
        # TODO: Make an empty visited set, an empty order list, and a queue
        #       using deque imported from collections at the top of this file.
        # TODO: Add start to the queue and mark it visited immediately.
        # TODO: While the queue is not empty, remove the first vertex,
        #       append it to order, and enqueue any unvisited neighbors.
        #       Mark neighbors visited when they enter the queue.
        # TODO: Return order.
        # Assume start exists in self.adj.
        
        """Return a BFS visitation list starting at start."""
        visited = {start}
        order = []
        queue = deque([start])

        while queue:
            vertex = queue.popleft()
            order.append(vertex)
            for neighbor in self.adj[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return order
