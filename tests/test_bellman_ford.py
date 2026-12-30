import math
import unittest

from bellman_ford import Graph, build_example


class BellmanFordTests(unittest.TestCase):
    def test_example_shortest_distances_and_predecessors(self):
        distances, predecessors = build_example().bellman_ford(0, show_plot=False)
        self.assertEqual(distances, [0, 2, 4, 2, 7])
        self.assertEqual(predecessors[3], 4)

    def test_example_path_reconstruction(self):
        graph = build_example()
        distances, predecessors = graph.bellman_ford(0, show_plot=False)
        self.assertEqual(
            graph.reconstruct_path(predecessors, 0, 3), [0, 2, 4, 3]
        )

    def test_source_to_itself_is_single_vertex_path(self):
        graph = Graph(2)
        _, predecessors = graph.bellman_ford(0, show_plot=False)
        self.assertEqual(graph.reconstruct_path(predecessors, 0, 0), [0])

    def test_unreachable_vertex_has_infinite_distance_and_no_path(self):
        graph = Graph(3)
        graph.add_edge(0, 1, 5)
        distances, predecessors = graph.bellman_ford(0, show_plot=False)
        self.assertEqual(distances[:2], [0, 5])
        self.assertTrue(math.isinf(distances[2]))
        self.assertIsNone(graph.reconstruct_path(predecessors, 0, 2))

    def test_zero_weight_edge(self):
        graph = Graph(2)
        graph.add_edge(0, 1, 0)
        distances, _ = graph.bellman_ford(0, show_plot=False)
        self.assertEqual(distances, [0, 0])

    def test_negative_edge_improves_existing_route(self):
        graph = Graph(4)
        graph.add_edge(0, 1, 5)
        graph.add_edge(0, 2, 2)
        graph.add_edge(2, 1, -4)
        graph.add_edge(1, 3, 3)
        distances, predecessors = graph.bellman_ford(0, show_plot=False)
        self.assertEqual(distances, [0, -2, 2, 1])
        self.assertEqual(graph.reconstruct_path(predecessors, 0, 3), [0, 2, 1, 3])

    def test_parallel_edges_are_all_considered(self):
        graph = Graph(2)
        graph.add_edge(0, 1, 8)
        graph.add_edge(0, 1, 3)
        distances, _ = graph.bellman_ford(0, show_plot=False)
        self.assertEqual(distances, [0, 3])
        self.assertEqual(graph.network[0][1]["weights"], [8, 3])

    def test_self_loop_with_positive_weight(self):
        graph = Graph(2)
        graph.add_edge(0, 0, 4)
        graph.add_edge(0, 1, 2)
        distances, _ = graph.bellman_ford(0, show_plot=False)
        self.assertEqual(distances, [0, 2])

    def test_reachable_negative_cycle_is_detected(self):
        graph = Graph(3)
        graph.add_edge(0, 1, 1)
        graph.add_edge(1, 2, -2)
        graph.add_edge(2, 1, -2)
        with self.assertRaisesRegex(ValueError, "negative-weight cycle"):
            graph.bellman_ford(0, show_plot=False)

    def test_disconnected_negative_cycle_does_not_affect_source(self):
        graph = Graph(4)
        graph.add_edge(0, 1, 3)
        graph.add_edge(2, 3, -2)
        graph.add_edge(3, 2, -2)
        distances, _ = graph.bellman_ford(0, show_plot=False)
        self.assertEqual(distances[:2], [0, 3])
        self.assertTrue(math.isinf(distances[2]))
        self.assertTrue(math.isinf(distances[3]))

    def test_invalid_vertex_count_is_rejected(self):
        for value in (0, -1, 1.5, "3", True):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    Graph(value)

    def test_invalid_source_is_rejected(self):
        graph = Graph(2)
        for value in (-1, 2, 1.5, "0", True):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    graph.bellman_ford(value, show_plot=False)

    def test_invalid_edge_vertices_are_rejected(self):
        graph = Graph(2)
        invalid_pairs = ((-1, 0), (0, 2), (0.5, 1), ("0", 1), (True, 1))
        for source, destination in invalid_pairs:
            with self.subTest(source=source, destination=destination):
                with self.assertRaises(ValueError):
                    graph.add_edge(source, destination, 1)

    def test_non_finite_and_non_numeric_weights_are_rejected(self):
        graph = Graph(2)
        for weight in (math.nan, math.inf, -math.inf, "2", None, True):
            with self.subTest(weight=weight):
                with self.assertRaises(ValueError):
                    graph.add_edge(0, 1, weight)

    def test_predecessor_length_is_validated(self):
        graph = Graph(2)
        with self.assertRaises(ValueError):
            graph.reconstruct_path([None], 0, 1)

    def test_cyclic_predecessors_are_rejected(self):
        graph = Graph(3)
        with self.assertRaisesRegex(ValueError, "contain a cycle"):
            graph.reconstruct_path([None, 2, 1], 0, 1)

    def test_out_of_range_predecessor_is_rejected(self):
        graph = Graph(3)
        with self.assertRaisesRegex(ValueError, "outside the graph"):
            graph.reconstruct_path([None, 7, 0], 0, 1)

    def test_non_integer_predecessor_is_rejected(self):
        graph = Graph(3)
        for invalid in (1.5, "0", True):
            with self.subTest(invalid=invalid):
                with self.assertRaisesRegex(ValueError, "must be an integer"):
                    graph.reconstruct_path([None, invalid, 0], 0, 1)

    def test_predecessors_must_be_a_list_or_tuple(self):
        graph = Graph(2)
        with self.assertRaisesRegex(ValueError, "list or tuple"):
            graph.reconstruct_path("00", 0, 1)


if __name__ == "__main__":
    unittest.main()
