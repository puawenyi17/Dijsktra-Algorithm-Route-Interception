class Vertex:
    def __init__(self, idx):
        self.idx = idx
        self.neighbours_list = []
        self.location_type = "non-station"
        self.time = 0
        self.cost = 0
        self.previous_node = None

    def add_neighbour(self, v):
        self.neighbours_list.append(v)

    def __lt__(self,other) -> bool:
        #prioritize cost over others
        if self.cost == other.cost:
            return self.time < other.time
        return self.cost < other.cost
    
    def __gt__(self,other) -> bool:
        #prioritize cost over others
        if self.cost == other.cost:
            return self.time < other.time
        return self.cost < other.cost
    
    def __le__(self,other) -> bool:
        #prioritize cost over others
        if self.cost == other.cost:
            return self.time <= other.time
        return self.cost <= other.cost
    
    def __ge__(self,other) -> bool:
        #prioritize cost over others
        if self.cost == other.cost:
            return self.time >= other.time
        return self.cost >= other.cost

class Graph:

    def __init__(self):
        self.edges = []

    def construct_edges(self, roads):
        self.edges = (max(u[0] for u in roads) + 1) * [0]

        for u_idx, v_idx, cost, time in roads:
            if self.edges[u_idx] == 0:
                self.edges[u_idx] = Vertex(u_idx)
            
            if self.edges[v_idx] == 0:
                self.edges[v_idx] = Vertex(v_idx)

            self.edges[u_idx].add_neighbour((v_idx, time, cost))
