"""
BFS and DFS on a graph stored as an adjacency list.

BFS (Breadth-First Search): visits nodes level by level using a QUEUE.
DFS (Depth-First Search):   goes as deep as possible first using a STACK
                            (or recursion, which uses the call stack).
"""

from collections import deque


class Graph:
    def __init__(self, directed=False):
        self.adj = {}
        self.directed = directed

    def add_edge(self, u, v):
        self.adj.setdefault(u, [])
        self.adj.setdefault(v, [])
        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)

    # ---------- BFS ----------
    def bfs(self, start):
        visited = {start}
        queue = deque([start])
        order = []

        while queue:
            node = queue.popleft()          # take from the FRONT
            order.append(node)
            for neighbour in self.adj[node]:
                if neighbour not in visited:
                    visited.add(neighbour)  # mark when ENQUEUED
                    queue.append(neighbour)
        return order

    # ---------- DFS (recursive) ----------
    def dfs_recursive(self, start):
        visited = set()
        order = []

        def visit(node):
            visited.add(node)
            order.append(node)
            for neighbour in self.adj[node]:
                if neighbour not in visited:
                    visit(neighbour)

        visit(start)
        return order

    # ---------- DFS (iterative, with explicit stack) ----------
    def dfs_iterative(self, start):
        visited = set()
        stack = [start]
        order = []

        while stack:
            node = stack.pop()              # take from the TOP
            if node in visited:
                continue
            visited.add(node)
            order.append(node)
            # push in reverse so the first neighbour is visited first
            for neighbour in reversed(self.adj[node]):
                if neighbour not in visited:
                    stack.append(neighbour)
        return order


if __name__ == "__main__":
    g = Graph()
    edges = [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"),
             ("C", "F"), ("E", "F")]
    for u, v in edges:
        g.add_edge(u, v)

    print("Adjacency list:")
    for node, neighbours in g.adj.items():
        print(f"  {node}: {neighbours}")

    print("\nBFS from A           :", g.bfs("A"))
    print("DFS (recursive) at A :", g.dfs_recursive("A"))
    print("DFS (iterative) at A :", g.dfs_iterative("A"))
