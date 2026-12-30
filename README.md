# Bellman-Fold: Bellman-Ford Shortest Path Visualization

A Python implementation of the **Bellman-Ford single-source shortest-path algorithm**, with a step-by-step visualization of edge relaxation.

The project demonstrates shortest-path computation in directed, weighted graphs containing positive, zero, and negative edge weights. It also detects negative-weight cycles reachable from the selected source vertex.

## Project overview

- Computes shortest distances from one source vertex to all reachable vertices.
- Supports negative edge weights.
- Detects reachable negative-weight cycles.
- Tracks predecessor vertices to describe shortest-path routes.
- Records distance states and relaxed edges after each pass.
- Visualizes the graph and the algorithm's progress.
- Stops early when a complete pass makes no updates.

## How the algorithm works

Bellman-Ford repeatedly relaxes every edge. For an edge ( (u,v) ) with weight ( w(u,v) ), the current estimate is improved when:

\[
d[u] \neq \infty
\quad\text{and}\quad
d[u] + w(u,v) < d[v].
\]

When this condition holds, the update is:

\[
d[v] \leftarrow d[u] + w(u,v),
\qquad
\operatorname{pred}[v] \leftarrow u.
\]

The algorithm performs at most ( |V|-1 ) complete passes. A shortest simple path cannot contain more than ( |V|-1 ) edges. One additional scan checks for a reachable negative-weight cycle:

\[
\exists (u,v)\in E:
d[u] \neq \infty
\;\land\;
d[u]+w(u,v)<d[v].
\]

If such an edge exists after the relaxation passes, a reachable negative-weight cycle is present.

## Example graph

The following directed graph is the example built by `build_example()` in `bellman_ford.py`.

```mermaid
flowchart LR
    n0((0)) -->|2| n1((1))
    n0 -->|4| n2((2))
    n1 -->|2| n3((3))
    n2 -->|4| n3
    n2 -->|3| n4((4))
    n4 -->|-5| n3
```

For source vertex **0**, the shortest distances are:

| Vertex | Shortest distance | One shortest route |
|---:|---:|---|
| 0 | 0 | 0 |
| 1 | 2 | 0 → 1 |
| 2 | 4 | 0 → 2 |
| 3 | 2 | 0 → 2 → 4 → 3 |
| 4 | 7 | 0 → 2 → 4 |

The negative edge from vertex 4 to vertex 3 improves the route to vertex 3:

\[
4+3+(-5)=2.
\]

There is no negative-weight cycle reachable from vertex 0 in this example.

## Implementation architecture

The project is organized into a small execution flow: the example graph is built, the algorithm computes distances and predecessors, and the visualization and result printer present the outcome.

```mermaid
flowchart TD
    A["Start: run bellman_ford.py"] --> B["build_example()"]
    B --> C["Graph: vertices and weighted edges"]
    C --> D["bellman_ford(source)"]
    D --> E["Initialize distances and predecessors"]
    E --> F["Relax every edge for up to V - 1 passes"]
    F --> G{"Any updates in this pass?"}
    G -->|Yes| F
    G -->|No| H["Check for reachable negative cycle"]
    H --> I{"Further relaxation possible?"}
    I -->|Yes| J["Raise negative-cycle error"]
    I -->|No| K["Return distances and predecessors"]
    K --> L["Visualize relaxation history"]
    K --> M["Print shortest-path results"]
```

**Main components**

| Component | Responsibility |
|---|---|
| `Graph` | Stores vertices, edge list, and a NetworkX directed graph. |
| `add_edge()` | Validates and adds a weighted directed edge. |
| `bellman_ford()` | Performs relaxation, records history, and checks for negative cycles. |
| `visualize()` | Draws the graph states; relaxed edges and updated vertices are highlighted. |
| `print_solution()` | Prints each vertex's distance and predecessor. |
| `build_example()` | Creates the five-vertex demonstration graph. |

## Installation and execution

**Requirements:** Python 3.9+, NetworkX, and Matplotlib.

Clone the repository:

```bash
git clone https://github.com/hananbahi527/Bellman-Fold.git
cd Bellman-Fold
```

Create and activate a virtual environment:

**Windows PowerShell**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies and run the program:

```bash
python -m pip install -r requirements.txt
python bellman_ford.py
```

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Complexity analysis

Let (V=|V|) be the number of vertices and (E=|E|) the number of edges.

| Resource | Complexity | Explanation |
|---|---:|---|
| Time | (O(VE)) | At most (V-1) passes over all edges, plus one detection scan. |
| Core auxiliary space | (O(V)) | Distance and predecessor arrays. |
| Graph storage | (O(V+E)) | Vertices and directed edges. |
| Visualization history | (O(V^2)) | Up to (V) snapshots, each containing (V) distances. |

## Project structure

```text
Bellman-Fold/
├── .github/
│   └── workflows/
│       └── tests.yml             # Run the unit tests on pushes and pull requests
├── tests/
│   └── test_bellman_ford.py      # Automated tests for algorithm behavior
├── .gitignore                    # Excludes caches, virtual environments, and generated files
├── README.md                     # Project overview, diagrams, usage, and complexity
├── bellman_ford.py               # Graph class, Bellman-Ford algorithm, and visualization
├── report.md                     # Detailed mathematical and technical report
└── requirements.txt              # Python dependencies
```

## Limitations

- Negative cycles are detected only when reachable from the selected source.
- The visualization is intended for small educational graphs.
- The graph is directed; add edges in both directions to represent an undirected connection.
- The implementation records predecessor vertices, but does not currently expose a separate path-reconstruction function.

## References

1. Richard Bellman, “On a Routing Problem,” *Quarterly of Applied Mathematics*, 1958.
2. L. R. Ford Jr., *Network Flow Theory*, RAND Corporation, 1956.
3. Thomas H. Cormen et al., *Introduction to Algorithms*, 4th ed., MIT Press, 2022.
4. [CP-Algorithms — Bellman-Ford](https://cp-algorithms.com/graph/bellman_ford.html)
5. [NetworkX documentation](https://networkx.org/documentation/stable/)
6. [Matplotlib documentation](https://matplotlib.org/stable/)

## Authors

**Hanan Ayman** · **Norhan Emad**
