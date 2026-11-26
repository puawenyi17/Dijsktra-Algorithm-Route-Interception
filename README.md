# Dijkstra Route Interception

A work-in-progress Python implementation of a Dijkstra-style shortest-path search for a route-interception problem.

## Problem

Given a directed road network and a traveller moving through a cyclic sequence of train stations, find an interception route while prioritising:

1. Lowest total travel cost
2. Lowest travel time when costs are tied

## The scenario

You are driving to meet a friend who is travelling on a train. The train travels in one direction around a loop of stations. You and your friend start at the same time, and you must reach a station at exactly the same time as the train.

You cannot stop and wait along the way. Of all valid interception routes, the goal is to find the one with the lowest driving cost. If multiple routes have the same cost, choose the one with the shortest driving time.

## Locations and roads as a graph

Each location is identified by an integer, such as `0`, `1`, or `2`. A location can be a train station or an ordinary location. In graph terminology, each location is a **vertex**.

Each road is a directed **edge** between two locations. The `roads` list describes a road using:

```python
(from_location, to_location, cost, travel_time)
```

For example, `(0, 1, 2, 2)` describes a road from location `0` to location `1` that costs `2` and takes `2` minutes. Roads are one-way: this tuple alone does not create a road from `1` back to `0`.

## The train loop

The `stations` list describes the train's route. Each tuple is:

```python
(station_location, time_to_next_station)
```

Stations appear in the order the train visits them. After the final station in the list, the train travels back to the first station and repeats the loop.

The other inputs are:

- `start`: the location where the driver starts.
- `friendStart`: the station where the friend starts.

## Example

```python
roads = [
    (0, 1, 2, 2),
    (1, 2, 3, 1),
    (2, 3, 10, 1),
    (3, 0, 10, 1),
]

stations = [(3, 3), (2, 2)]
start = 0
friendStart = 3
```

The directed road network is:
```
                         0
                        / \
    3 -> 0: cost 10,   /   \   0 -> 1: cost 2,
            1 min     /     1           2 min
                     /       \
                    /         \  1 -> 2: cost 3, 1min
                   3 <--------- 2
                2 -> 3: cost 10, 1 min
```

Locations `2` and `3` are stations; `0` and `1` are ordinary locations. The friend starts at station `3`. The train travels from `3` to `2` in 3 minutes, and then from `2` back to `3` in 2 minutes.

The driver starts at `0` and follows `0 -> 1 -> 2`. The drive takes `2 + 1 = 3` minutes and costs `2 + 3 = 5`. The train also reaches station `2` after 3 minutes, so the intended result is:

```python
(5, 3, [0, 1, 2])
# (total_cost, total_time, route)
```

If no valid interception route exists, the intended result is `None`.

## Project status

The example above illustrates the intended behaviour; the implementation still needs correctness and complexity checks. In the version originally inspected, the friend-position helper uses a global `friendStart` instead of the argument passed to `intercept`, which can cause this example to fail.

## Run

```bash
py dijsktra_interception.py