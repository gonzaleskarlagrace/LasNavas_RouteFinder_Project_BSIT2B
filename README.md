# Las Navas Poblacion Pathfinder
A console-based pathfinding app modeling road connections in the Las Navas poblacion (Northern Samar).

## Municipality & Simplifications
Area modeled: Las Navas poblacion landmarks, municipal facilities, and connecting roads (weights in meters).

Simplifications: Roads are modeled as two-way edges. Brgy. Lumalaog is included as an isolated node with no road edges (hanging bridge under construction / boat-only access) to demonstrate a no-route search.

## Graph Representation
The map is stored as a weighted adjacency dictionary via build_graph() in graph_data.py:

```text
{location: {neighbor_location: distance_in_meters}}
```
## Algorithms
Dijkstra (Member 2): Explores the lowest accumulated distance first using a priority queue to find shortest paths on non-negative weighted roads.

A* (Member 3): Uses g_cost + heuristic (defaulting to 0 when no coordinate heuristic is provided, staying admissible and matching Dijkstra's shortest path).

Both functions accept (graph, start, goal) and return (path, total_distance) or (None, None) if no route exists.

## How to Run
Keep graph_data.py, algorithms.py, main.py, and README.md in the same folder.

Open a terminal in that folder and run:


```bash
python main.py
```
Select 5 to run the required test cases, or 1–4 to list locations and search manually.

## Sample Outputs

```text
--- Running Required Test Cases ---
[Dijkstra (Member 2)] Shortest route from 'Las Navas Public Market' to 'Municipal Hall':
  Las Navas Public Market -> D' Turbanada Transport -> Kagang's Hometel -> Municipal Hall
  Total distance: 270 meters

[A* (Member 3)] Shortest route from 'Las Navas Public Market' to 'Municipal Hall':
  Las Navas Public Market -> D' Turbanada Transport -> Kagang's Hometel -> Municipal Hall
  Total distance: 270 meters

[Dijkstra (No-Route Test)] No route exists from 'Las Navas Public Market' to 'Brgy. Lumalaog'.

[A* (No-Route Test)] No route exists from 'Las Navas Public Market' to 'Brgy. Lumalaog'.
```
## Contributions
Member 1 — Gonzales, Karla Grace (Map & Graph Architect, Overall Testing): Built the Las Navas poblacion road graph and Brgy. Lumalaog isolated node. Test overall code functions.

Member 2 — Ortecio, Zangilaine (Algorithm Engineer A): Implemented dijkstra.

Member 3 — De Leon, Aleah Jean (Algorithm Engineer B): Implemented astar.

Member 4 — Ferreras, Jordin Princess (Console UI & Docs Lead): Integrated the modules, built main.py validation and menu, ran the required tests, and wrote README.md.
