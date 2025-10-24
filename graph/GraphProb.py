class GraphUsingAdjacencyList:
    
    def __init__(self, v):
        self.v = v
        self.adj = [[] for _ in range(v)]
    
    def add_edges(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)
    
    def print_graph(self):
        for i in range(len(self.adj)):
            for j in range(len(self.adj[i])):
                print(self.adj[i][j], end=" ")
            print()

# Main execution
if __name__ == "__main__":
    # Create graph with 4 vertices
    graph = GraphUsingAdjacencyList(4)
    
    # Add edges
    graph.add_edges(0, 1)
    graph.add_edges(0, 2)
    graph.add_edges(1, 2)
    graph.add_edges(1, 3)
    
    # Print adjacency list and graph
    print(graph.adj)
    graph.print_graph()
    