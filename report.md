# Bellman-Ford Algorithm: Shortest Paths with Negative Edge Weights

**Course project**  
**Authors:** Hanan Ayman and Norhan Emad

## Abstract

The Bellman-Ford algorithm finds shortest paths from a selected source vertex to every reachable vertex in a weighted directed graph. Unlike Dijkstra's algorithm, it can process negative edge weights. It can also detect a negative-weight cycle reachable from the source, in which case a finite shortest path is not defined for vertices affected by that cycle. This report explains the algorithm, presents a worked example, and describes its Python implementation with step-by-step graph visualization.

## 1. Introduction

Graphs are mathematical structures used to represent objects and the relationships between them. A graph consists of vertices and edges; in a weighted graph, each edge has a numerical weight that may represent distance, time, cost, or another quantity.

A common graph problem is the **single-source shortest-path problem**: given a source vertex, determine the minimum total edge weight required to reach every other vertex.

Dijkstra's algorithm is widely used when all edge weights are non-negative. However, it is not generally suitable for graphs containing negative edge weights. Bellman-Ford addresses this limitation by repeatedly examining and relaxing every edge. It also checks whether a reachable negative-weight cycle exists.

## 2. Problem description and importance

For a directed weighted graph G = (V, E), a source vertex s, and an edge weight function w(u, v), the goal is to find the minimum total weight of a path from s to each reachable vertex.

Negative edge weights can occur in models where an edge represents a gain, credit, rebate, or negative cost. A negative-weight cycle is a cycle whose edge weights sum to a value below zero. If such a cycle is reachable from the source, traversing it repeatedly can reduce the path cost without bound. Therefore, a finite shortest-path value does not exist for destinations reachable from that cycle.

## 3. How Bellman-Ford works

### 3.1 Initialization

Set the source distance to zero and all other distances to infinity:

d[s] = 0, and d[v] = infinity for every v other than s.

### 3.2 Edge relaxation

For every edge from u to v with weight w(u, v), test whether the route through u improves the current distance to v:

d[u] is finite and d[u] + w(u, v) < d[v].

If the condition is true, update:

d[v] = d[u] + w(u, v).

The algorithm processes all edges for at most V - 1 passes. A shortest simple path can contain no more than V - 1 edges, so these passes are sufficient when there is no reachable negative-weight cycle. An implementation may stop earlier if a complete pass makes no updates.

### 3.3 Negative-weight cycle detection

After the relaxation passes, inspect every edge once more. If an edge can still be relaxed from a vertex whose distance is finite, a negative-weight cycle is reachable from the source.

## 4. Worked example

Consider five vertices, labelled 0 through 4, and the following directed edges:

| From | To | Weight |
|---:|---:|---:|
| 0 | 1 | 2 |
| 0 | 2 | 4 |
| 1 | 3 | 2 |
| 2 | 4 | 3 |
| 2 | 3 | 4 |
| 4 | 3 | -5 |

Choose vertex 0 as the source. Initially, the distances are:

[0, infinity, infinity, infinity, infinity].

The final shortest distances are:

[0, 2, 4, 2, 7].

The route 0 → 1 → 3 has a cost of 2 + 2 = 4. The route 0 → 2 → 4 → 3 has a cost of 4 + 3 - 5 = 2, so the negative edge improves the distance to vertex 3.

| Vertex | Distance from 0 |
|---:|---:|
| 0 | 0 |
| 1 | 2 |
| 2 | 4 |
| 3 | 2 |
| 4 | 7 |

There is no negative-weight cycle reachable from vertex 0 in this example.

## 5. Python implementation and visualization

The implementation is provided in bellman_ford.py. It stores the directed edges, initializes the distance and predecessor arrays, and relaxes the edges for up to V - 1 passes.

For each pass, it records a copy of the distance array and the edges that were relaxed. The visualization displays the initial state and the recorded states after relaxation. Relaxed edges are highlighted in red, while vertices whose distances changed are highlighted in green.

The implementation also stores predecessor vertices. A predecessor records the vertex immediately before a vertex on the best path currently known. NetworkX is used to represent and draw the graph, and Matplotlib displays the figures. The Bellman-Ford relaxation logic itself is implemented directly in the project.

## 6. Complexity analysis

Let V be the number of vertices and E the number of edges.

- **Time complexity:** O(VE). The algorithm performs at most V - 1 passes over all E edges, followed by one additional scan for negative-cycle detection.
- **Core auxiliary space:** O(V) for the distance and predecessor arrays.
- **Graph storage:** O(V + E).
- **Visualization history:** up to O(V²), because up to V distance snapshots may each contain V values.

Bellman-Ford is usually slower than Dijkstra's algorithm on graphs with non-negative edge weights, but it is suitable when negative edge weights must be supported.

## 7. Limitations and possible extensions

The algorithm detects negative-weight cycles that are reachable from the chosen source. A cycle in a disconnected part of the graph will not be detected by a single-source run.

The current visualization is designed for small graphs. Larger graphs may require a different layout or an interactive interface to remain readable.

Possible extensions include reconstructing and displaying complete shortest paths, allowing users to enter custom graphs, and comparing Bellman-Ford with Dijkstra's algorithm on graphs with non-negative weights.

## 8. Conclusion

Bellman-Ford is an important single-source shortest-path algorithm because it supports negative edge weights and can detect reachable negative-weight cycles. Its repeated edge-relaxation process provides a systematic way to improve path estimates. Although its worst-case time complexity is O(VE), it remains useful when negative weights make Dijkstra's algorithm unsuitable.

The Python implementation demonstrates the algorithm through a worked example and a visualization of its relaxation steps. The example shows how a negative edge can improve a previously calculated shortest-path value.

## References

1. Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein, *Introduction to Algorithms*, 4th ed., MIT Press, 2022.
2. Richard Bellman, “On a Routing Problem,” *Quarterly of Applied Mathematics*, vol. 16, no. 1, 1958, pp. 87–90.
3. L. R. Ford Jr., *Network Flow Theory*, RAND Corporation, Paper P-923, 1956.
4. [CP-Algorithms — Bellman-Ford Algorithm](https://cp-algorithms.com/graph/bellman_ford.html).
5. [NetworkX documentation](https://networkx.org/documentation/stable/).
6. [Matplotlib documentation](https://matplotlib.org/stable/).
