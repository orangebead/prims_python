class Vertex:
    def __init__(self, id):
        self.id = id
        self.connected_vertices = [] 

    def add_neighbor(self, vertex):
        if vertex not in self.connected_vertices:
            self.connected_vertices.append(vertex)

    def __repr__(self):
        return f"Vertex({self.id})"

class Graph:
    def __init__(self, num_vertices):
        self.matrix = [[0] * num_vertices for _ in range(num_vertices)]
        self.vertices = [Vertex(i) for i in range(num_vertices)]
    
    def add_edge(self, vertex1ID, vertex2ID, weight):
        self.matrix[vertex1ID][vertex2ID] = weight
        self.matrix[vertex2ID][vertex1ID] = weight
        vertex1 = self.vertices[vertex1ID]
        vertex2 = self.vertices[vertex2ID]
        vertex1.add_neighbor(vertex2)
        vertex2.add_neighbor(vertex1)
    

    def checkIfConnected(self, vertex1ID, vertex2ID):
        if self.matrix[vertex1ID][vertex2ID] != 0:
            return True
        return False
    
    def print_graph(self):
        print("\nGraph Structure:")
        print("-" * 50)
        for v in self.vertices:
            neighbor_ids = [n.id for n in v.connected_vertices]
            print(f"Vertex {v.id} is connected to: {neighbor_ids}")
    
    def print_matrix(self):
        print("\nAdjacency Matrix:")
        print("-" * 50)
        print("   ", end="")
        for i in range(len(self.vertices)):
            print(f"{i:4}", end="")
        print()
        
        for i, row in enumerate(self.matrix):
            print(f"{i}: ", end="")
            for val in row:
                print(f"{val:4}", end="")
            print()

    def prims(self):
        if len(self.vertices) == 0:
            return [], []
        minimum_spanning_tree = [False] * len(self.vertices)
        mst_vertices = []
        mst_edges = []
        start_vertex = self.vertices[0]
        minimum_spanning_tree[start_vertex.id] = True
        mst_vertices.append(start_vertex)
        while len(mst_vertices) < len(self.vertices):
            min_weight = float('inf')
            from_vertex = None
            to_vertex = None
            for v in mst_vertices:
                for neighbor in v.connected_vertices:
                    if not minimum_spanning_tree[neighbor.id]:
                        edge_weight = self.matrix[v.id][neighbor.id]
                        if edge_weight < min_weight and edge_weight != 0:
                            min_weight = edge_weight
                            from_vertex = v
                            to_vertex = neighbor
            if to_vertex is None:
                print("Graph is not connected. Minimum Spanning Tree cannot be formed.")
                break;
            minimum_spanning_tree[to_vertex.id] = True
            mst_vertices.append(to_vertex)
            mst_edges.append((from_vertex, to_vertex, min_weight))

        return mst_vertices, mst_edges


    def isConnected(self):
        visited = [False] * len(self.vertices)
        def dfs(vertex):
            visited[vertex.id] = True
            for neighbor in vertex.connected_vertices:
                if not visited[neighbor.id]:
                    dfs(neighbor)
        dfs(self.vertices[0])
        return all(visited)

    def hamiltonian_cycle(self):
        path = [-1] * len(self.vertices)
        path[0] = self.vertices[0].id
        
        def is_safe(v, pos, path):
            if self.matrix[path[pos-1]][v] == 0:
                return False
            
            for i in range(pos):
                if path[i] == v:
                    return False
            
            return True

        def ham_cycle_util(pos):
            if pos == len(self.vertices):
                if self.matrix[path[pos-1]][path[0]] != 0:
                    return True
                else:
                    return False

            for v in range(1, len(self.vertices)):
                if is_safe(v, pos, path):
                    path[pos] = v
                    if ham_cycle_util(pos + 1):
                        return True
                    path[pos] = -1
            
            return False

        if ham_cycle_util(1) == False:
            print("Solution does not exist")
            return None

        cycle = []
        for id in path:
            cycle.append(self.vertices[id])
        cycle.append(self.vertices[path[0]])
        
        return cycle



