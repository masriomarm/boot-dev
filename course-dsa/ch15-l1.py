from collections import deque


class Graph:
    def breadth_first_search(self, v):
        visited = []
        waiting = deque()
        # waiting = list(self.graph.get(v))

        waiting.append(v)
        while len(waiting):
            current = waiting.popleft()
            visited.append(current)
            neighbours = sorted(self.graph.get(current))
            for neighbour in neighbours:
                if neighbour not in visited and neighbour not in waiting:
                    waiting.append(neighbour)
        return visited

    # don't touch below this line

    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        if u in self.graph.keys():
            self.graph[u].add(v)
        else:
            self.graph[u] = set([v])
        if v in self.graph.keys():
            self.graph[v].add(u)
        else:
            self.graph[v] = set([u])

    def __repr__(self):
        result = ""
        for key in self.graph.keys():
            result += f"Vertex: '{key}'\n"
            for v in sorted(self.graph[key]):
                result += f"has an edge leading to --> {v} \n"
        return result
