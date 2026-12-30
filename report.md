# Bellman-Ford Algorithm: Shortest Paths with Negative Edge Weights

**Course project**  
**Authors:** Hanan Ayman and Norhan Emad

## Abstract

The Bellman-Ford algorithm finds shortest paths from a selected source vertex to every reachable vertex in a weighted directed graph. Unlike Dijkstra's algorithm, it can process negative edge weights. It can also detect a negative-weight cycle reachable from the source, in which case a finite shortest-path value is not defined for destinations affected by that cycle. This report presents the mathematical model, explains edge relaxation, works through an example, and describes the Python implementation and visualization.

## 1. Introduction

Graphs represent objects and relationships. A weighted graph assigns a numerical value to each edge, which may represent distance, time, cost, or another quantity.

The **single-source shortest-path problem** asks for the minimum total edge weight needed to reach each vertex from a selected source. Dijkstra's algorithm is commonly used when all edge weights are non-negative. Bellman-Ford also handles negative edge weights and detects negative-weight cycles reachable from the source.

## 2. Mathematical model

Represent the input as a directed weighted graph:

\[
G=(V,E),
\]

where \(V\) is the set of vertices and \(E\) is the set of directed edges. Each edge \((u,v)\in E\) has weight \(w(u,v)\in\mathbb{R}\). Given a source \(s\in V\), the desired shortest-path value is:

\[
\delta(s,v)=
\begin{cases}
\text{minimum path weight from }s\text{ to }v, & \text{if }v\text{ is reachable},\\
\infty, & \text{otherwise}.
\end{cases}
\]

The algorithm maintains an estimate \(d[v]\) for each vertex. Initially:

\[
d[s]=0,
\qquad
d[v]=\infty\quad\forall v\in V,\;v\ne s.
\]

For each edge \((u,v)\) with weight \(w(u,v)\), relaxation checks:

\[
d[u]\ne\infty
\quad\land\quad
d[u]+w(u,v)<d[v].
\]

If true, it updates:

\[
d[v]\leftarrow d[u]+w(u,v),
\qquad
\operatorname{pred}[v]\leftarrow u.
\]

The predecessor array records the previous vertex on the best route currently known for each vertex.

## 3. Algorithm procedure

1. **Initialize:** Set the source distance to zero and all other distances to infinity.
2. **Relax edges:** Process every edge and update a destination when a shorter route is found.
3. **Repeat:** Perform at most \(|V|-1\) complete passes. If no reachable negative cycle exists, a shortest path can be chosen to be simple and therefore contains at most \(|V|-1\) edges.
4. **Early stop:** If a complete pass makes no updates, later passes cannot improve the estimates, so the implementation stops.
5. **Detect negative cycles:** Scan the edges once more. If an edge from a reachable vertex can still be relaxed, a reachable negative-weight cycle exists.

A reachable negative-weight cycle can be traversed repeatedly to reduce the route cost without bound for vertices reachable from that cycle. A disconnected negative cycle does not affect a single-source run from the chosen source.

## 4. Worked example

Consider five vertices, labelled 0 through 4, and the following directed weighted edges:

| From | To | Weight |
|---:|---:|---:|
| 0 | 1 | 2 |
| 0 | 2 | 4 |
| 1 | 3 | 2 |
| 2 | 4 | 3 |
| 2 | 3 | 4 |
| 4 | 3 | -5 |

~~~mermaid
flowchart LR
    n0((0)) -->|2| n1((1))
    n0 -->|4| n2((2))
    n1 -->|2| n3((3))
    n2 -->|4| n3
    n2 -->|3| n4((4))
    n4 -->|-5| n3
~~~

Choose vertex 0 as the source. The initial distance vector is:

\[
d^{(0)}=[0,\infty,\infty,\infty,\infty].
\]

The final shortest-distance vector is:

\[
d=[0,2,4,2,7].
\]

The route from 0 to 3 through vertex 1 costs:

\[
0\to1\to3:\quad 2+2=4.
\]

The route through vertices 2 and 4 costs:

\[
0\to2\to4\to3:\quad 4+3-5=2.
\]

The second route is shorter, so the shortest distance to vertex 3 is 2.

| Vertex | Distance from 0 | One shortest route |
|---:|---:|---|
| 0 | 0 | 0 |
| 1 | 2 | 0 → 1 |
| 2 | 4 | 0 → 2 |
| 3 | 2 | 0 → 2 → 4 → 3 |
| 4 | 7 | 0 → 2 → 4 |

There is no negative-weight cycle reachable from vertex 0 in this example.

## 5. Implementation architecture

~~~mermaid
flowchart TD
    A["Run bellman_ford.py"] --> B["build_example()"]
    B --> C["Create graph and add weighted edges"]
    C --> D["bellman_ford(source)"]
    D --> E["Initialize distance and predecessor arrays"]
    E --> F["Relax all edges"]
    F --> G{"Any distance updated?"}
    G -->|Yes, and passes remain| F
    G -->|No| H["Check for reachable negative cycle"]
    G -->|Pass limit reached| H
    H --> I{"An edge can still be relaxed?"}
    I -->|Yes| J["Raise ValueError"]
    I -->|No| K["Return distances and predecessors"]
    K --> L["Visualize recorded states"]
    K --> M["Print distances and reconstructed paths"]
~~~

The main responsibilities are:

- **Graph:** validates the vertex count and stores the vertices, edge list, and NetworkX directed graph used for drawing.
- **add_edge():** validates endpoints and finite numeric weights. The edge list retains parallel edges; the drawing groups their weights on one connection.
- **bellman_ford():** initializes estimates, relaxes edges, records history, stops early when a pass makes no updates, and checks for reachable negative cycles.
- **reconstruct_path():** follows predecessor links to return a route to a reachable target. It returns None when the target is unreachable.
- **visualize():** draws the initial state and recorded passes, highlighting relaxed connections and updated vertices.
- **print_solution():** prints distances and predecessors, and can also display reconstructed routes.
- **build_example():** creates the five-vertex demonstration graph.

NetworkX and Matplotlib are used for graph representation and drawing. The Bellman-Ford relaxation logic is implemented directly in the project.

## 6. Bellman-Ford and Dijkstra

Both algorithms solve the single-source shortest-path problem, but they have different assumptions and trade-offs.

| Property | Bellman-Ford | Dijkstra |
|---|---|---|
| Edge weights | Supports negative, zero, and positive weights | Requires non-negative weights for its standard correctness guarantee |
| Negative-cycle detection | Detects a negative-weight cycle reachable from the source | Does not detect negative-weight cycles |
| Typical time complexity | \(O(VE)\) | \(O((V+E)\log V)\) with a binary heap and adjacency lists |
| Typical use | Graphs where negative edge weights may occur | Graphs with non-negative edge weights |

Bellman-Ford is generally slower, but its support for negative edge weights and reachable negative-cycle detection makes it appropriate for a broader class of weighted graphs. When all weights are non-negative, Dijkstra is usually preferred for its better performance.

## 7. Complexity analysis

Let \(V=|V|\) be the number of vertices and \(E=|E|\) the number of edges, counting parallel edges separately.

- **Time complexity:** \(O(VE)\). There are at most \(V-1\) passes over all edges, followed by one negative-cycle detection scan.
- **Core solver space:** \(O(V)\) for distance and predecessor arrays.
- **Graph storage:** \(O(V+E)\) for vertices and the complete edge list.
- **Visualization history:** \(O(V^2+VE)\) in the worst case. The algorithm can store up to \(V\) distance snapshots of length \(V\), and up to \(E\) relaxed-edge records per pass.

Early stopping can reduce the number of passes on some inputs, but the worst-case time complexity remains \(O(VE)\).

## 8. Testing and input validation

The project uses Python's built-in unittest framework. Tests cover the example result, path reconstruction, unreachable vertices, zero-weight edges, negative edges that improve a route, parallel edges, positive self-loops, reachable negative cycles, and disconnected negative cycles.

Input validation rejects non-positive or non-integer vertex counts, invalid source and endpoint indices, and weights that are not finite integers or floating-point numbers.

The GitHub Actions workflow runs the test suite on Python 3.10, 3.11, and 3.12 for pushes and pull requests targeting the main branch.

## 9. Limitations and possible extensions

Only negative-weight cycles reachable from the chosen source are detected. A cycle in a disconnected part of the graph will not be detected by a single-source run.

The visualization is designed for small graphs. Larger graphs may require a different layout or an interactive interface to remain readable.

Possible extensions include accepting graph data from a file or user interface, comparing Bellman-Ford with Dijkstra's algorithm on non-negative graphs, and exporting visualizations for reports.

## 10. Conclusion

Bellman-Ford is an important single-source shortest-path algorithm because it supports negative edge weights and detects reachable negative-weight cycles. Its repeated edge-relaxation process systematically improves path estimates. Although its worst-case time complexity is \(O(VE)\), it remains useful when negative weights make Dijkstra's algorithm unsuitable.

The Python implementation demonstrates the algorithm through a worked example and a visualization of its relaxation steps. It also validates input, handles parallel edges, and reconstructs shortest routes from predecessor information.

## References

1. Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein, *Introduction to Algorithms*, 4th ed., MIT Press, 2022.
2. Richard Bellman, “On a Routing Problem,” *Quarterly of Applied Mathematics*, vol. 16, no. 1, 1958, pp. 87–90.
3. L. R. Ford Jr., *Network Flow Theory*, RAND Corporation, Paper P-923, 1956.
4. [CP-Algorithms — Bellman-Ford Algorithm](https://cp-algorithms.com/graph/bellman_ford.html).
5. [NetworkX documentation](https://networkx.org/documentation/stable/).
6. [Matplotlib documentation](https://matplotlib.org/stable/).
