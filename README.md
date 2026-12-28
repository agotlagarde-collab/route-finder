# Pambujan Route Finder

A console application that models part of Poblacion, Pambujan, Northern Samar as a graph and finds a route between two locations using BFS or DFS.

## Team

- Agot Lagarde
- Mary Jane Surio
- Riza Escala
- Merly Merino

See [CONTRIBUTIONS.md](CONTRIBUTIONS.md) for each member's work.

## How to Run

Requires Python 3. No extra packages are needed.

```
python main.py
```

1. Choose `1` to find a route, `2` to list places, `3` for the no-route demo, or `0` to exit.
2. Enter the starting point and destination (number or full name).
3. Choose `1` (BFS), `2` (DFS), or `3` (both).

## Files

| File | Content |
|---|---|
| `main.py` | Menu, input, and output |
| `algorithms.py` | BFS and DFS |
| `graph.py` | Builds the graph |
| `municipality_graph.json` | Places and connections |
| `tests/test_routes.py` | Tests (`python tests/test_routes.py`) |

## Area and Assumptions

- The model covers selected places and streets in Poblacion, Pambujan.
- It has 20 nodes: 3 places (Municipal Hall, Rural Health Unit, Public Market) and 17 streets.
- An edge means two streets are connected, or a place is located on that street.
- All connections are two-way.
- There are no distances or travel costs.
- This is a simplified classroom model, not a verified navigation map.

### Data Sources

https://www.philatlas.com/barangays.html

https://www.waze.com/live-map/directions/ph/eastern-visayas/pambujan/poblacion-district-8?to=place.ChIJQeBbIU8jCjMRsJyfTWqGmvE

https://mapcarta.com/15737452#google_vignette


## Graph Representation

The graph is an adjacency list stored in a Python dictionary. Each key is a location, and its value is a list of directly connected locations.

```python
"Pambujan Municipal Hall": ["Magallanes Street"]
```

## Algorithms

Both algorithms are written by hand. No pathfinding library is used.

**Breadth-First Search (BFS)** uses a queue. It checks all locations one connection away, then two, and so on. It returns a route with the fewest connections.

**Depth-First Search (DFS)** uses a stack. It follows one path as far as it can, then backtracks. It returns a valid route, but not always the shortest.

## Testing

| Test | Input | Result |
|---|---|---|
| Unknown location | `Manila` | Shows "Unknown location" and asks again |
| BFS route | 16 to 11 | Route with 2 connections |
| DFS route | 16 to 11 | Route with 6 connections |
| No route | Menu option 3 (Public Market disconnected on a copy) | BFS and DFS both report no route |
| All pairs | Every start and destination, both algorithms (800 searches) | Every route starts and ends correctly and follows existing edges |

The all-pairs check was run with a separate temporary script.

## Sample Output

Route from 16 to 11, using both algorithms, then the no-route demo.

```
--- BFS ---
  Step 1 : Sixto Balanquit Boulevard
  Step 2 : Magallanes Street
  Step 3 : Blanca Street
  Total connections: 2

--- DFS ---
  Step 1 : Sixto Balanquit Boulevard
  Step 2 : Magallanes Street
  Step 3 : Del Rosario Street
  Step 4 : Taft Avenue
  Step 5 : Jazmin Street
  Step 6 : Solana Street
  Step 7 : Blanca Street
  Total connections: 6

DEMO: Public Market is temporarily disconnected.

--- BFS ---
No route exists between these locations.

--- DFS ---
No route exists between these locations.
```
