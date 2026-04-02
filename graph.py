class Graph:
    def __init__(self):
        self.graph = {}

    def add_connection(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(v)
        self.graph[v].append(u)

    def users(self):
        return list(self.graph.keys())

    def get_neighbors(self, user):
        return self.graph.get(user, [])
