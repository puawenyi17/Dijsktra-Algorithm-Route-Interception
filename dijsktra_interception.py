class Vertex:
    def __init__(self, idx):
        self.idx = idx
        self.neighbours_list = []
        self.location_type = "non-station"
        self.time = 0
        self.cost = 0
        self.previous_node = None
        # Position of this state in IndexedMinHeap.items; -1 means not in it.
        # This is an attribute, not a function or the location ID (idx).
        self.heap_index = -1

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
            return self.time > other.time
        return self.cost > other.cost
    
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
        self.location_best_state = (max(u[0] for u in roads) + 1) * [None]

    def construct_edges(self, roads):
        self.edges = (max(u[0] for u in roads) + 1) * [0]

        for u_idx, v_idx, cost, time in roads:
            if self.edges[u_idx] == 0:
                self.edges[u_idx] = Vertex(u_idx)
            
            if self.edges[v_idx] == 0:
                self.edges[v_idx] = Vertex(v_idx)

            self.edges[u_idx].add_neighbour((v_idx, time, cost))

    def construct_state_comparison_table(self,train_loop_time):
        self.location_best_state = [[None for _ in range(train_loop_time)]
        for _ in range(len(self.edges))]

    def state_comparison_table(self, location_idx, new_state, candidate):
    
        old_best = self.location_best_state[location_idx][new_state]
        if old_best is None or candidate < old_best:
            self.location_best_state[location_idx][new_state] = candidate
            return True

        return False


class IndexedMinHeap:
    """Keep the next cheapest search state at the front of a binary heap.

    Each item is a Vertex used as a search state. Vertex.__lt__ compares
    cost first, then time; the smaller pair has the higher priority. The
    heap is not a fully sorted list: each parent only needs to be no greater
    than its children. Therefore items[0] is always a minimum.

    For an item at index i, its parent is at (i - 1) // 2 and its children
    are at 2*i + 1 and 2*i + 2, if those indices exist. Each queued state
    stores its current position as state.heap_index. It is -1 before the
    state is inserted and after it is popped. This lets us find a queued
    state directly when its priority improves, without scanning the list.

    Example (letters represent states and numbers represent their costs):
      Push A:5, B:8, C:3: items = [C:3, B:8, A:5].
      The indices are C.heap_index = 0, B.heap_index = 1, A.heap_index = 2.
      If B's cost improves to 1, push_or_decrease(B) moves it upward:
          items = [B:1, C:3, A:5].
      pop() removes B, puts A at the root and moves A down:
          items = [C:3, A:5]; B.heap_index = -1.
      _swap updates both remaining states' heap_index values as they move.

    Heap reordering takes O(log n) for n queued states; list append is
    amortized O(1). The heap stores O(n) references to states.
    """

    def __init__(self):
        # A list stores the binary tree level by level, starting at the root.
        self.items = []

    def __bool__(self):
        # Allows `while my_heap:` to stop when the heap is empty.
        return bool(self.items)

    def _swap(self, first, second):
        """Swap two positions and keep each state's recorded index accurate."""
        self.items[first], self.items[second] = self.items[second], self.items[first]
        self.items[first].heap_index = first
        self.items[second].heap_index = second

    def push_or_decrease(self, state):
        """Insert a new state or move an improved queued state upwards.

        The caller must update state.cost and state.time before this call.
        For a state already in the heap, its (cost, time) priority must only
        improve: an increased priority would need a downward move instead.
        """
        if state.heap_index == -1:
            # New state: append it at the end before checking its parent.
            state.heap_index = len(self.items)
            self.items.append(state)

        # Existing state: its heap_index tells us where its priority changed.
        index = state.heap_index
        while index > 0:
            parent = (index - 1) // 2
            if not self.items[index] < self.items[parent]:
                break
            # A smaller child must move above its parent. _swap fixes indices.
            self._swap(index, parent)
            index = parent

    def pop(self):
        """Remove and return the minimum; the heap must not be empty."""
        # Save the root, then remove the last item to fill the root's gap.
        minimum = self.items[0]
        last = self.items.pop()
        # The returned state no longer has a position in the heap.
        minimum.heap_index = -1
        if self.items:
            # If other items remain, put the former last item at the root.
            self.items[0] = last
            last.heap_index = 0
            index = 0
            while True:
                left = 2 * index + 1
                right = left + 1
                smallest = index
                # Find the smallest among the current item and its children.
                if left < len(self.items) and self.items[left] < self.items[smallest]:
                    smallest = left
                if right < len(self.items) and self.items[right] < self.items[smallest]:
                    smallest = right
                if smallest == index:
                    break
                # Move the larger item down and update both indices.
                self._swap(index, smallest)
                index = smallest
        return minimum


def get_friend_position(current_state, all_stations, total_loop_time, station_time, friendStart):

    """Return the friend's station at the state's time, or None in transit.

    all_stations follows the train's loop order, and station_time holds each
    station's travel time to the next. The friend starts at friendStart.
    The scan takes O(T) time and O(1) auxiliary space for T stations.
    """

    #find the starting station location of freind 
    find_station_time = 0
    for index in range(len(all_stations)):
            if friendStart == all_stations[index]:
                friend_current_station_index = index

    #Our traverse location time is modulo by sum of total all station traverse time to decrease difficulty of calculation 
    current_time = current_state.time
    current_time %= total_loop_time

    #calculate the total station traverse time after traversing around the stations between a current total time 
    #break out the loop after friend is ahead from us or at same station as us   
    for _ in station_time:
            if current_time > find_station_time:
                find_station_time += station_time[friend_current_station_index]
                friend_current_station_index = (friend_current_station_index+1) % (len(all_stations))
            else:
                break

    #when the current total time matches the total station traverse time taken by friend
    #then friend is on the end station location
    if current_time == find_station_time:
            return all_stations[friend_current_station_index]
    
    #return none when friend is currently not on a station
    return None


def dijsktra_interception(roads, stations, start, friendStart):
    """Find the minimum-cost interception, breaking cost ties by time.

    A state is (location, time modulo the train-loop time). With P denoting
    the loop time, the search uses O(P*V + E) space and
    O(P*(V + E)*log(P*V) + P*V*T) time for T stations. In the
    assignment P <= 100, T <= 20 and E >= V, giving O(V + E) space
    and O(E log V) time.
    """
    graph = Graph(roads)
    my_heap = IndexedMinHeap()

    station_time = [None] * len(stations)
    all_stations = [None] * len(stations)
    train_loop_time = 0
        
    for idx in range(len(stations)):
      all_stations[idx] , station_time[idx] = stations[idx][0] , stations[idx][1]
      graph.edges[all_stations[idx]].location_type = "station"
      train_loop_time += stations[idx][1]

    graph.construct_state_comparison_table(train_loop_time)
    # Each location/phase pair has one state object and at most one heap entry.
    states = [[None for _ in range(train_loop_time)] for _ in range(len(graph.edges))]
    start_state = Vertex(start)
    states[start][0] = start_state
    graph.location_best_state[start][0] = (0, 0)
    my_heap.push_or_decrease(start_state)

    while my_heap:
        current_vertex = my_heap.pop()
        cost = current_vertex.cost
        time = current_vertex.time

        if graph.edges[current_vertex.idx].location_type == "station" and current_vertex.idx == get_friend_position(
            current_vertex, all_stations, train_loop_time, station_time, friendStart):
            # The first matching state removed from the heap is optimal.
            path = []
            while current_vertex is not None:
                path.append(current_vertex.idx)
                current_vertex = current_vertex.previous_node
            path.reverse()
            return (cost, time, path)

        for neighbour in graph.edges[current_vertex.idx].neighbours_list:
            location, travel_time, road_cost = neighbour
            new_cost = cost + road_cost
            new_time = time + travel_time
            phase = new_time % train_loop_time
            candidate = (new_cost, new_time)

            if graph.state_comparison_table(location, phase, candidate):
                next_state = states[location][phase]
                if next_state is None:
                    next_state = Vertex(location)
                    states[location][phase] = next_state
                next_state.cost = new_cost
                next_state.time = new_time
                next_state.previous_node = current_vertex
                # The priority has decreased; restore the heap ordering.
                my_heap.push_or_decrease(next_state)

    return None


def intercept(roads, stations, start, friendStart):
    """Assignment-compatible name for the route-interception search."""
    return dijsktra_interception(roads, stations, start, friendStart)


if __name__ == "__main__":
    roads = [(0,1,35,7), (1,2,5,4), (2,0,35,6), (0,4,10,5), (4,1,22,3),
             (1,5,60,4), (5,3,70,2), (3,0,10,7)]
    stations = [(4,2), (5,1), (3,4)]
    start = 0
    friendStart = 3
    print(dijsktra_interception(roads, stations, start, friendStart))
