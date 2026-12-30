"""
Bellman-Ford shortest paths with step-by-step graph visualization.

Supports negative edge weights and detects negative-weight cycles
reachable from the selected source vertex.
"""

import math

import matplotlib.pyplot as plt
import networkx as nx


class Graph:
    """Directed weighted graph with a Bellman-Ford shortest-path solver."""

    def __init__(self, vertices):
        if vertices <= 0:
            raise ValueError("The graph must contain at least one vertex.")

        self.vertices = vertices
        self.edges = []
        self.network = nx.DiGraph()
        self.network.add_nodes_from(range(vertices))

    def add_edge(self, source, destination, weight):
        """Add a directed edge from source to destination."""
        if not (0 <= source < self.vertices and 0 <= destination < self.vertices):
            raise ValueError("Vertex index is outside the graph.")
        if not isinstance(weight, (int, float)) or not math.isfinite(weight):
            raise ValueError("Edge weight must be a finite number.")

        self.edges.append((source, destination, weight))
        self.network.add_edge(source, destination, weight=weight)

    def bellman_ford(self, source, show_plot=True):
        """Return shortest distances and predecessors from source."""
        if not 0 <= source < self.vertices:
            raise ValueError("Source vertex is outside the graph.")

        distances = [math.inf] * self.vertices
        predecessors = [None] * self.vertices
        distances[source] = 0

        distance_history = [distances.copy()]
        relaxed_history = [[]]
        updated_nodes_history = [{source}]

        for _ in range(self.vertices - 1):
            relaxed_edges = []
            updated_nodes = set()

            for start, end, weight in self.edges:
                if distances[start] != math.inf:
                    candidate = distances[start] + weight
                    if candidate < distances[end]:
                        distances[end] = candidate
                        predecessors[end] = start
                        relaxed_edges.append((start, end))
                        updated_nodes.add(end)

            distance_history.append(distances.copy())
            relaxed_history.append(relaxed_edges)
            updated_nodes_history.append(updated_nodes)

            if not relaxed_edges:
                break

        # A further possible improvement means a reachable negative cycle.
        for start, end, weight in self.edges:
            if distances[start] != math.inf and distances[start] + weight < distances[end]:
                if show_plot:
                    self.visualize(
                        distance_history, relaxed_history, updated_nodes_history
                    )
                raise ValueError(
                    "The graph contains a negative-weight cycle "
                    "reachable from the source."
                )

        if show_plot:
            self.visualize(distance_history, relaxed_history, updated_nodes_history)

        return distances, predecessors

    def visualize(self, distance_history, relaxed_history, updated_nodes_history):
        """Plot the initial state and each recorded relaxation pass."""
        steps = len(distance_history)
        columns = 2
        rows = math.ceil(steps / columns)
        figure, axes = plt.subplots(rows, columns, figsize=(14, 5 * rows))
        axes = list(axes.flatten()) if hasattr(axes, "flatten") else [axes]

        positions = nx.circular_layout(self.network)
        edge_labels = nx.get_edge_attributes(self.network, "weight")

        for step, axis in enumerate(axes):
            if step >= steps:
                axis.axis("off")
                continue

            nx.draw_networkx_edges(
                self.network,
                positions,
                ax=axis,
                arrows=True,
                arrowstyle="-|>",
                arrowsize=18,
                width=1.5,
                edge_color="gray",
                connectionstyle="arc3,rad=0.05",
            )
            nx.draw_networkx_nodes(
                self.network,
                positions,
                ax=axis,
                node_size=850,
                node_color="lightblue",
                edgecolors="black",
            )

            if step > 0 and relaxed_history[step]:
                nx.draw_networkx_edges(
                    self.network,
                    positions,
                    ax=axis,
                    edgelist=relaxed_history[step],
                    edge_color="red",
                    width=3,
                    arrows=True,
                    arrowstyle="-|>",
                    arrowsize=20,
                )

            changed_nodes = updated_nodes_history[step]
            if changed_nodes:
                nx.draw_networkx_nodes(
                    self.network,
                    positions,
                    ax=axis,
                    nodelist=list(changed_nodes),
                    node_size=850,
                    node_color="lightgreen",
                    edgecolors="black",
                )

            labels = {
                vertex: (
                    f"{vertex}\n{distance_history[step][vertex]}"
                    if distance_history[step][vertex] != math.inf
                    else f"{vertex}\n∞"
                )
                for vertex in self.network.nodes
            }
            nx.draw_networkx_labels(
                self.network, positions, ax=axis, labels=labels, font_weight="bold"
            )
            nx.draw_networkx_edge_labels(
                self.network,
                positions,
                ax=axis,
                edge_labels=edge_labels,
                font_color="darkred",
                font_size=10,
            )
            axis.set_title(
                "Initial distances"
                if step == 0
                else f"After relaxation pass {step}"
            )
            axis.axis("off")

        figure.suptitle(
            "Bellman-Ford: shortest-path updates",
            fontsize=15,
            fontweight="bold",
        )
        figure.tight_layout()
        plt.show()

    def print_solution(self, distances, predecessors):
        """Print each vertex's distance and predecessor."""
        print("Vertex | Distance from source | Previous vertex")
        print("-" * 48)
        for vertex, distance in enumerate(distances):
            shown_distance = "∞" if distance == math.inf else distance
            previous = "-" if predecessors[vertex] is None else predecessors[vertex]
            print(f"{vertex:>6} | {shown_distance:>20} | {previous:>15}")


def build_example():
    """Build the five-vertex example used in the project."""
    graph = Graph(5)
    graph.add_edge(0, 1, 2)
    graph.add_edge(0, 2, 4)
    graph.add_edge(1, 3, 2)
    graph.add_edge(2, 4, 3)
    graph.add_edge(2, 3, 4)
    graph.add_edge(4, 3, -5)
    return graph


if __name__ == "__main__":
    example_graph = build_example()
    source_vertex = 0

    try:
        shortest_distances, previous_vertices = example_graph.bellman_ford(
            source_vertex, show_plot=True
        )
        example_graph.print_solution(shortest_distances, previous_vertices)
    except ValueError as error:
        print(f"Error: {error}")
