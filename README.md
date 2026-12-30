<div align="center">

# Bellman-Fold

### Watch Shortest Paths Unfold.

**What if the shortest route isn't the most obvious one?**

Bellman-Fold brings the Bellman-Ford algorithm to life through step-by-step graph visualization. Explore how distances evolve, see how negative edge weights change the optimal route, and understand how reachable negative-weight cycles are detected.

*Not just finding the shortest path — understanding how it happens.*

<img src="assets/hero.svg" alt="Futuristic directed graph representing shortest-path relaxation" width="100%"/>

[![Python tests](https://github.com/hananbahi527/Bellman-Fold/actions/workflows/tests.yml/badge.svg)](https://github.com/hananbahi527/Bellman-Fold/actions/workflows/tests.yml)

</div>

## Features

- Finds shortest distances from one source to every reachable vertex.
- Supports positive, zero, and negative edge weights.
- Detects negative-weight cycles reachable from the selected source.
- Supports parallel edges and reconstructs shortest routes.
- Records relaxation states, highlights updates, and stops early when a pass makes no changes.
- Validates vertex counts, indices, and finite numeric edge weights.
- Runs automated tests on Python 3.10, 3.11, and 3.12 through GitHub Actions.

## See the algorithm in action

The animated illustration uses the same five-vertex example graph. Cyan highlights show edges being considered for relaxation, while purple outlines draw attention to vertices whose distance estimates can change.

<p align="center">
  <img src="assets/relaxation-demo.svg" alt="Animated Bellman-Ford relaxation passes on the example graph" width="720"/>
</p>

The visual uses the same example graph and illustrates the repeated edge-relaxation process.

## How it works

For a directed edge \((u,v)\) with weight \(w(u,v)\), relaxation checks:

\[
d[u] \ne \infty
\quad\text{and}\quad
d[u]+w(u,v)<d[v].
\]

If the condition is true, the distance and predecessor are updated:

\[
d[v]\leftarrow d[u]+w(u,v),
\qquad
\operatorname{pred}[v]\leftarrow u.
\]

The algorithm performs at most \(|V|-1\) complete passes. A shortest path can be chosen to be simple when no reachable negative cycle exists, so it uses at most \(|V|-1\) edges. One further scan detects whether an edge from a reachable vertex can still be relaxed; if so, a reachable negative-weight cycle exists.

## Example

~~~mermaid
flowchart LR
    n0((0)) -->|2| n1((1))
    n0 -->|4| n2((2))
    n1 -->|2| n3((3))
    n2 -->|4| n3
    n2 -->|3| n4((4))
    n4 -->|-5| n3
~~~

For source vertex **0**, the shortest distances and routes are:

| Vertex | Distance | One shortest route |
|---:|---:|---|
| 0 | 0 | 0 |
| 1 | 2 | 0 → 1 |
| 2 | 4 | 0 → 2 |
| 3 | 2 | 0 → 2 → 4 → 3 |
| 4 | 7 | 0 → 2 → 4 |

The route to vertex 3 through vertices 2 and 4 costs \(4+3-5=2\), which is shorter than the route through vertex 1, whose cost is 4.

## Installation

**Requirements:** Python 3.10 or later.

~~~bash
git clone https://github.com/hananbahi527/Bellman-Fold.git
cd Bellman-Fold
python -m venv .venv
~~~

Activate the environment:

**Windows PowerShell**
~~~powershell
.venv\Scripts\Activate.ps1
~~~

**macOS / Linux**
~~~bash
source .venv/bin/activate
~~~

Install dependencies and run:

~~~bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python bellman_ford.py
~~~

Run the test suite:

~~~bash
python -m unittest discover -s tests -v
~~~

## Main API

~~~python
from bellman_ford import Graph

graph = Graph(4)
graph.add_edge(0, 1, 5)
graph.add_edge(0, 2, 2)
graph.add_edge(2, 1, -4)
graph.add_edge(1, 3, 3)

distances, predecessors = graph.bellman_ford(0, show_plot=False)
path = graph.reconstruct_path(predecessors, 0, 3)

print(distances)  # [0, -2, 2, 1]
print(path)       # [0, 2, 1, 3]
~~~

- **Graph(vertices):** creates a graph with a positive integer number of vertices.
- **add_edge(source, destination, weight):** adds a directed edge; parallel edges are supported.
- **bellman_ford(source, show_plot=True):** returns distance and predecessor lists. Raises ValueError when a negative-weight cycle reachable from the source exists.
- **reconstruct_path(predecessors, source, target):** returns a route, or None if the target is unreachable.
- **print_solution(distances, predecessors, source=None):** prints distances and predecessors, and optionally reconstructed routes.

## Bellman-Ford vs. Dijkstra

| Property | Bellman-Ford | Dijkstra |
|---|---|---|
| Negative edge weights | Supported | Not supported by the standard algorithm |
| Negative-cycle detection | Detects reachable negative-weight cycles | Does not provide this check |
| Typical time complexity | \(O(VE)\) | \(O((V+E)\log V)\) with a binary heap and adjacency lists |
| Best fit | Graphs that may contain negative weights | Graphs with non-negative weights |

Bellman-Ford trades speed for the ability to handle negative edge weights and detect reachable negative cycles. For graphs with non-negative weights, Dijkstra is usually the more efficient choice.

## Complexity

Let \(V=|V|\) and \(E=|E|\), counting parallel edges separately.

| Resource | Complexity | Explanation |
|---|---:|---|
| Time | \(O(VE)\) | At most \(V-1\) edge passes plus one detection scan. |
| Core solver space | \(O(V)\) | Distance and predecessor lists. |
| Graph storage | \(O(V+E)\) | Vertices and the complete edge list. |
| Visualization history | \(O(V^2+VE)\) | Distance snapshots plus recorded relaxed edges. |

Early stopping can reduce work on some inputs, but does not change the worst-case time complexity.

## Limitations

- Only negative cycles reachable from the selected source are detected.
- The graph is directed; add both directions for an undirected connection.
- The visualization is designed for small graphs.
- Weights must be finite integers or floating-point numbers.

## References

1. Richard Bellman, “On a Routing Problem,” *Quarterly of Applied Mathematics*, 1958.
2. L. R. Ford Jr., *Network Flow Theory*, RAND Corporation, 1956.
3. Thomas H. Cormen et al., *Introduction to Algorithms*, 4th ed., MIT Press, 2022.
4. [CP-Algorithms — Bellman-Ford](https://cp-algorithms.com/graph/bellman_ford.html)
5. [NetworkX documentation](https://networkx.org/documentation/stable/)
6. [Matplotlib documentation](https://matplotlib.org/stable/)
