"""
Bellman-Ford shortest paths with step-by-step graph visualization.

The solver supports finite positive, zero, and negative edge weights,
preserves parallel edges, and detects negative-weight cycles reachable
from the selected source vertex.
"""

import math
from numbers import Integral

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.lines import Line2D
from matplotlib.patches import Patch


class Graph:
    """Directed weighted graph with a Bellman-Ford shortest-path solver."""

    def __init__(self, vertices):
        if isinstance(vertices, bool) or not isinstance(vertices, Integral):
            raise ValueError("The number of vertices must be a positive integer.")
        if vertices <= 0:
            raise ValueError("The graph must contain at least one vertex.")

        self.vertices = int(vertices)
        self.edges = []
        # DiGraph is used for drawing; the edge list remains authoritative and
        # retains parallel edges for the Bellman-Ford computation.
        self.network = nx.DiGraph()
        self.network.add_nodes_from(range(self.vertices))

    def _validate_vertex(self, vertex, label="Vertex"):
        if isinstance(vertex, bool) or not isinstance(vertex, Integral):
            raise ValueError(f"{label} index must be an integer.")
        if not 0 <= vertex < self.vertices:
            raise ValueError(f"{label} index is outside the graph.")

    @staticmethod
    def _validate_weight(weight):
        if isinstance(weight, bool) or not isinstance(weight, (int, float)):
            raise ValueError("Edge weight must be a finite real number.")
        try:
            finite = math.isfinite(weight)
        except OverflowError:
            finite = False
        if not finite:
            raise ValueError("Edge weight must be a finite real number.")

    def add_edge(self, source, destination, weight):
        """Add a directed edge; parallel edges are supported."""
        self._validate_vertex(source, "Source vertex")
        self._validate_vertex(destination, "Destination vertex")
        self._validate_weight(weight)

        self.edges.append((int(source), int(destination), weight))
        existing = self.network.get_edge_data(int(source), int(destination))
        weights = [] if existing is None else list(existing["weights"])
        weights.append(weight)
        self.network.add_edge(
            int(source),
            int(destination),
            weights=weights,
            weight=weight,
        )

    def bellman_ford(self, source, show_plot=True):
        """Return shortest distances and predecessors from source.

        Raises:
            ValueError: If source is invalid or a reachable negative cycle
                exists.
        """
        self._validate_vertex(source, "Source")
        source = int(source)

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

            if not updated_nodes:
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

    def reconstruct_path(self, predecessors, source, target):
        """Reconstruct a shortest path, or return None when target is unreachable."""
        self._validate_vertex(source, "Source")
        self._validate_vertex(target, "Target")
        if not isinstance(predecessors, (list, tuple)):
            raise ValueError("Predecessors must be a list or tuple.")
        if len(predecessors) != self.vertices:
            raise ValueError("Predecessor list length must match the graph.")

        for vertex, predecessor in enumerate(predecessors):
            if predecessor is None:
                continue
            if isinstance(predecessor, bool) or not isinstance(predecessor, Integral):
                raise ValueError(
                    f"Predecessor for vertex {vertex} must be an integer or None."
                )
            if not 0 <= predecessor < self.vertices:
                raise ValueError(
                    f"Predecessor for vertex {vertex} is outside the graph."
                )

        source, target = int(source), int(target)
        if source == target:
            return [source]
        if predecessors[target] is None:
            return None

        path = []
        current = target
        visited = set()
        while current is not None:
            if current in visited:
                raise ValueError("Predecessors contain a cycle; path cannot be reconstructed.")
            visited.add(current)
            path.append(current)
            if current == source:
                return list(reversed(path))
            current = predecessors[current]
        return None

    def visualize(self, distance_history, relaxed_history, updated_nodes_history):
        """Plot the initial state and each recorded relaxation pass."""
        steps = len(distance_history)
        columns = 2
        rows = math.ceil(steps / columns)
        figure, axes = plt.subplots(rows, columns, figsize=(14, 5 * rows))
        axes = list(axes.flatten()) if hasattr(axes, "flatten") else [axes]

        positions = nx.circular_layout(self.network)
        edge_labels = {
            (start, end): ", ".join(map(str, data["weights"]))
            for start, end, data in self.network.edges(data=True)
        }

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
                # Draw each affected pair once; labels still show every
                # parallel edge weight in the graph.
                highlighted = list(dict.fromkeys(relaxed_history[step]))
                nx.draw_networkx_edges(
                    self.network,
                    positions,
                    ax=axis,
                    edgelist=highlighted,
                    edge_color="red",
                    width=3,
                    arrows=True,
                    arrowstyle="-|>",
                    arrowsize=20,
                    connectionstyle="arc3,rad=0.05",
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

        legend_items = [
            Patch(facecolor="lightblue", edgecolor="black", label="Unchanged vertex"),
            Patch(facecolor="lightgreen", edgecolor="black", label="Updated vertex"),
            Line2D([0], [0], color="red", linewidth=3, label="Relaxed edge"),
        ]
        figure.legend(
            handles=legend_items,
            loc="lower center",
            ncol=3,
            frameon=False,
            fontsize=10,
        )
        figure.suptitle(
            "Bellman-Ford: shortest-path updates",
            fontsize=15,
            fontweight="bold",
        )
        figure.tight_layout(rect=(0, 0.06, 1, 0.95))
        plt.show()
        plt.close(figure)

    def print_solution(self, distances, predecessors, source=None):
        """Print each vertex's distance and predecessor."""
        print("Vertex | Distance from source | Previous vertex | Shortest path")
        print("-" * 76)
        for vertex, distance in enumerate(distances):
            shown_distance = "∞" if distance == math.inf else distance
            previous = "-" if predecessors[vertex] is None else predecessors[vertex]
            if source is None:
                path_text = "not available"
            else:
                path = self.reconstruct_path(predecessors, source, vertex)
                path_text = "unreachable" if path is None else " → ".join(map(str, path))
            print(
                f"{vertex:>6} | {str(shown_distance):>20} | "
                f"{str(previous):>15} | {path_text}"
            )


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
        example_graph.print_solution(
            shortest_distances, previous_vertices, source=source_vertex
        )
    except ValueError as error:
        print(f"Error: {error}")
