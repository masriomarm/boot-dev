class Graph:
    def __init__(self):
        self.graph = dict()

    def add_edge(self, u, v):
        u_edges = self.graph.get(u, set())
        u_edges.add(v)
        self.graph[u] = set(u_edges)

        v_edges = self.graph.get(v, set())
        v_edges.add(u)
        self.graph[v] = set(v_edges)

    # don't touch below this line

    def edge_exists(self, u, v):
        if u in self.graph and v in self.graph:
            return (v in self.graph[u]) and (u in self.graph[v])
        return False
