# Bellman-Ford Algorithm: Shortest Paths with Negative Edge Weights

**Course project**  
**Authors:** Hanan Ayman and Norhan Emad

## Abstract

The Bellman-Ford algorithm finds shortest paths from a selected source vertex to every reachable vertex in a weighted directed graph. Unlike Dijkstra's algorithm, it can process negative edge weights. It can also detect a negative-weight cycle reachable from the source, in which case a finite shortest-path value is not defined for destinations affected by that cycle. This report introduces the mathematical model, explains edge relaxation, presents a worked example, and describes the Python implementation and its visualization.

## 1. Introduction

Graphs are mathematical structures used to represent objects and relationships. A graph consists of vertices and edges; in a weighted graph, each edge has a numerical weight that may represent distance, time, cost, or another quantity.

A common graph problem is the **single-source shortest-path problem**: given a source vertex, determine the minimum total edge weight required to reach every other vertex.

Dijkstra's algorithm is commonly used when all edge weights are non-negative. Bellman-Ford also handles negative edge weights and checks for negative-weight cycles reachable from the source.

## 2. Mathematical model

Represent the input as a directed weighted graph:

\[
G=(V,E),
\]

where (V) is the set of vertices and (E) is the set of directed edges. Each edge ((u,v)\in E) has a weight (w(u,v)\in\mathbb{R}). Given a source (s\in V), the goal is to calculate:

\[
\delta(s,v)=
\begin{cases}
\text{minimum path weight from }s\text{ to }v, & \text{if }v\text{ is reachable},\\
\infty, & \text{otherwise}.
\end{cases}
\]

The algorithm maintains an estimate (d[v]) for each vertex. Initially:

\[
d[s]=0,
\qquad
d[v]=\infty\quad\forall v\in V,\;v\ne s.
\]

For each edge ((u,v)) with weight (w(u,v)), relaxation checks whether the path through (u) gives a smaller estimate:

\[
d[u]\ne\infty
\quad\land\quad
d[u]+w(u,v)<d[v].
\]

If true, the algorithm updates:

\[
d[v]\leftarrow d[u]+w(u,v),
\qquad
\operatorname{pred}[v]\leftarrow u.
\]

The predecessor array stores the previous vertex associated with the best path estimate found so far.

## 3. Algorithm procedure

1. **Initialize:** Set the source distance to zero and all other distances to infinity.
2. **Relax edges:** Process every edge and update a destination when a shorter route is found.
3. **Repeat:** Perform at most (|V|-1) complete passes. A shortest simple path contains at most (|V|-1) edges.
4. **Early stop:** If a complete pass makes no updates, no later pass can improve the distances, so the implementation stops.
5. **Detect negative cycles:** Scan the edges once more. If an edge from a reachable vertex can still be relaxed, a reachable negative-weight cycle exists.

A negative-weight cycle has a total weight below zero. If it is reachable from the source, repeatedly traversing the cycle can decrease the path cost without bound for vertices reachable from that cycle. Consequently, a finite shortest-path value does not exist for those destinations.

## 4. Worked example

Consider five vertices, labelled 0 through 4, and these directed weighted edges:

| From | To | Weight |
|---:|---:|---:|
| 0 | 1 | 2 |
| 0 | 2 | 4 |
| 1 | 3 | 2 |
| 2 | 4 | 3 |
| 2 | 3 | 4 |
| 4 | 3 | -5 |

The graph can be represented as:

```mermaid
flowchart LR
    n0((0)) -->|2| n1((1))
    n0 -->|4| n2((2))
    n1 -->|2| n3((3))
    n2 -->|4| n3
    n2 -->|3| n4((4))
    n4 -->|-5| n3
```

Choose vertex 0 as the source. The initial distance vector, ordered by vertices 0 through 4, is:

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

Therefore, the second route is shorter, and the shortest distance to vertex 3 is 2.

| Vertex | Distance from 0 | One shortest route |
|---:|---:|---|
| 0 | 0 | 0 |
| 1 | 2 | 0 → 1 |
| 2 | 4 | 0 → 2 |
| 3 | 2 | 0 → 2 → 4 → 3 |
| 4 | 7 | 0 → 2 → 4 |

There is no negative-weight cycle reachable from vertex 0 in this example.

## 5. Implementation architecture

The Python program follows this flow:

```mermaid
flowchart TD
    A["Run bellman_ford.py"] --> B["build_example()"]
    B --> C["Create Graph and add weighted edges"]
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
    K --> M["Print the solution"]
```

The main responsibilities are:

- **Graph:** stores the vertex count, edge list, and NetworkX directed graph.
- **add_edge():** validates vertex indices and finite numerical weights before adding an edge.
- **bellman_ford():** initializes estimates, relaxes edges, records the algorithm's history, and checks for reachable negative cycles.
- **visualize():** draws the initial state and recorded passes. Relaxed edges are highlighted in red, and updated vertices are highlighted in green.
- **print_solution():** prints each vertex's distance and predecessor.
- **build_example():** creates the five-vertex graph used in the demonstration.

NetworkX is used to represent and draw the graph, and Matplotlib displays the figures. The Bellman-Ford relaxation logic itself is implemented directly in the project.

## 6. Complexity analysis

Let (V=|V|) be the number of vertices and (E=|E|) the number of edges.

- **Time complexity:** (O(VE)). The algorithm performs at most (V-1) passes over all (E) edges, followed by one additional scan for negative-cycle detection.
- **Core auxiliary space:** (O(V)) for the distance and predecessor arrays.
- **Graph storage:** (O(V+E)).
- **Visualization history:** up to (O(V^2)), because up to (V) distance snapshots may each contain (V) values.

Bellman-Ford is usually slower than Dijkstra's algorithm on graphs with non-negative edge weights, but it is suitable when negative edge weights must be supported.

## 7. Limitations and possible extensions

The algorithm detects negative-weight cycles that are reachable from the chosen source. A cycle in a disconnected part of the graph will not be detected by a single-source run.

The current visualization is designed for small graphs. Larger graphs may require a different layout or an interactive interface to remain readable.

Possible extensions include reconstructing and displaying complete shortest paths, allowing users to enter custom graphs, and comparing Bellman-Ford with Dijkstra's algorithm on graphs with non-negative weights.

## 8. Conclusion

Bellman-Ford is an important single-source shortest-path algorithm because it supports negative edge weights and can detect reachable negative-weight cycles. Its repeated edge-relaxation process provides a systematic way to improve path estimates. Although its worst-case time complexity is (O(VE)), it remains useful when negative weights make Dijkstra's algorithm unsuitable.

The Python implementation demonstrates the algorithm through a worked example and a visualization of its relaxation steps. The example shows how a negative edge can improve a previously calculated shortest-path value.

## References

1. Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein, *Introduction to Algorithms*, 4th ed., MIT Press, 2022.
2. Richard Bellman, “On a Routing Problem,” *Quarterly of Applied Mathematics*, vol. 16, no. 1, 1958, pp. 87–90.
3. L. R. Ford Jr., *Network Flow Theory*, RAND Corporation, Paper P-923, 1956.
4. [CP-Algorithms — Bellman-Ford Algorithm](https://cp-algorithms.com/graph/bellman_ford.html).
5. [NetworkX documentation](https://networkx.org/documentation/stable/).
6. [Matplotlib documentation](https://matplotlib.org/stable/).
