import math
import unittest

from bellman_ford import Graph, build_example


class BellmanFordTests(unittest.TestCase):
    def test_example_shortest_distances(self):
        graph = build_example()
        distances, predecessors = graph.bellman_ford(0, show_plot=False)

        self.assertEqual(distances, [0, 2, 4, 2, 7])
        self.assertEqual(predecessors[3], 4)

    def test_unreachable_vertex_stays_infinite(self):
        graph = Graph(3)
        graph.add_edge(0, 1, 5)

        distances, _ = graph.bellman_ford(0, show_plot=False)

        self.assertEqual(distances[0], 0)
        self.assertEqual(distances[1], 5)
        self.assertTrue(math.isinf(distances[2]))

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

        self.assertEqual(distances[0], 0)
        self.assertEqual(distances[1], 3)
        self.assertTrue(math.isinf(distances[2]))
        self.assertTrue(math.isinf(distances[3]))

    def test_invalid_source_is_rejected(self):
        graph = Graph(2)
        with self.assertRaises(ValueError):
            graph.bellman_ford(2, show_plot=False)

    def test_invalid_edge_vertex_is_rejected(self):
        graph = Graph(2)
        with self.assertRaises(ValueError):
            graph.add_edge(0, 2, 1)


if __name__ == "__main__":
    unittest.main()
