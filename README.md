# Bellman-Ford Shortest Path Visualization

A Python implementation of the **Bellman-Ford single-source shortest-path algorithm**, featuring a step-by-step visualization of edge relaxation.

The project demonstrates shortest-path computation in directed, weighted graphs with positive, zero, and negative edge weights. It also detects negative-weight cycles reachable from the selected source vertex.

## Features

- Computes shortest distances from a selected source vertex.
- Supports negative edge weights.
- Detects reachable negative-weight cycles.
- Tracks predecessor vertices.
- Records distance states and relaxed edges after each pass.
- Visualizes the initial state and each relaxation pass.
- Stops early when a complete pass makes no updates.

## Example

The example graph contains five vertices and the following directed edges:

| From | To | Weight |
|---:|---:|---:|
| 0 | 1 | 2 |
| 0 | 2 | 4 |
| 1 | 3 | 2 |
| 2 | 4 | 3 |
| 2 | 3 | 4 |
| 4 | 3 | -5 |

For source vertex **0**, the shortest distances are:

| Vertex | Shortest distance |
|---:|---:|
| 0 | 0 |
| 1 | 2 |
| 2 | 4 |
| 3 | 2 |
| 4 | 7 |

The route 0 → 2 → 4 → 3 has total weight 4 + 3 - 5 = 2.

## Installation

Requirements: Python 3.9+, NetworkX, and Matplotlib.

Clone the repository:

\`\`\`bash
git clone https://github.com/hananbahi527/Bellman-Fold.git
cd Bellman-Fold
\`\`\`

Create a virtual environment:

**Windows PowerShell**
\`\`\`powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
\`\`\`

**macOS / Linux**
\`\`\`bash
python3 -m venv .venv
source .venv/bin/activate
\`\`\`

Install the dependencies and run:

\`\`\`bash
python -m pip install -r requirements.txt
python bellman_ford.py
\`\`\`

Run the automated tests:

\`\`\`bash
python -m unittest discover -s tests -v
\`\`\`

## Algorithm

1. **Initialization:** Set the source distance to zero and all other distances to infinity.
2. **Relaxation:** For each edge (u, v) with weight w, update d[v] when d[u] + w is smaller, provided u is reachable.
3. **Early stopping:** Stop if a full pass makes no updates.
4. **Negative-cycle detection:** Scan all edges once more. If a reachable edge can still be relaxed, a reachable negative-weight cycle exists.

A shortest simple path contains at most V - 1 edges, so V - 1 passes are sufficient when no reachable negative-weight cycle exists.

## Complexity

Let V be the number of vertices and E the number of edges.

| Resource | Complexity |
|---|---|
| Time | O(V × E) |
| Core auxiliary space | O(V) |
| Graph storage | O(V + E) |
| Visualization history | Up to O(V²) |

## Project structure

\`\`\`text
Bellman-Fold/
├── bellman_ford.py
├── requirements.txt
├── README.md
├── report.md
├── .gitignore
└── tests/
    └── test_bellman_ford.py
\`\`\`

## Limitations

- Negative cycles are detected only if reachable from the selected source.
- The visualization is intended for small educational graphs.
- The graph is directed; add both directions to represent an undirected connection.

## References

- Richard Bellman, “On a Routing Problem,” *Quarterly of Applied Mathematics*, 1958.
- L. R. Ford Jr., *Network Flow Theory*, RAND Corporation, 1956.
- Thomas H. Cormen et al., *Introduction to Algorithms*, 4th ed., MIT Press, 2022.
- [CP-Algorithms — Bellman-Ford](https://cp-algorithms.com/graph/bellman_ford.html)
- [NetworkX documentation](https://networkx.org/documentation/stable/)
- [Matplotlib documentation](https://matplotlib.org/stable/)

## Authors

**Hanan Ayman** · **Norhan Emad**
