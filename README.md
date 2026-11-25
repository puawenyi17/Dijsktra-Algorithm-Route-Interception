# Dijkstra Route Interception

A work-in-progress Python implementation of a Dijkstra-style shortest-path search for a route-interception problem.

## Problem

Given a directed road network and a traveller moving through a cyclic sequence of train stations, find an interception route while prioritising:

1. Lowest total travel cost
2. Lowest travel time when costs are tied

## Input format

- `roads`: `(from_node, to_node, cost, travel_time)`
- `stations`: `(station_id, time_to_next_station)`
- `start`: starting road-network node
- `friendStart`: traveller's initial station

## Run

```bash
py dijsktra_interception.py