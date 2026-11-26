import heapq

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

    def __init__(self, roads):
        self.construct_edges(roads)


    def construct_edges(self, roads):
        self.edges = (max(u[0] for u in roads) + 1) * [0]

        for u_idx, v_idx, cost, time in roads:
            if self.edges[u_idx] == 0:
                self.edges[u_idx] = Vertex(u_idx)
            
            if self.edges[v_idx] == 0:
                self.edges[v_idx] = Vertex(v_idx)

            self.edges[u_idx].add_neighbour((v_idx, time, cost))

        


def dijsktra_interception(roads, stations, start, friendStart):
    graph = Graph(roads).edges
    my_heap = [graph[start]]
    discovered_list = [(start, 0)]

    station_time = [None] * len(stations)
    all_stations = [None] * len(stations)
    total_loop_time = 0
        
    for index in range(len(stations)):
      all_stations[index] , station_time[index] = stations[index][0] , stations[index][1]
      graph[all_stations[index]].location_type = "station"
      total_loop_time += stations[index][1]

    best_total_time = float('inf')
    best_total_cost = float('inf')
    best_state = None

    while my_heap:

        current_vertex = heapq.heappop(my_heap)
        cost = current_vertex.cost
        time = current_vertex.time

        if graph[current_vertex.idx].location_type == "station":
          if current_vertex.idx == get_friend_position(current_vertex, all_stations, total_loop_time, station_time):

            if best_total_cost > current_vertex.cost:
                best_total_cost = current_vertex.cost
                best_total_time = current_vertex.time
                best_state = current_vertex

            elif best_total_cost == current_vertex.cost and best_total_time > current_vertex.time:
                best_total_cost = current_vertex.cost
                best_total_time = current_vertex.time
                best_state = current_vertex


