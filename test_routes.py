# tests/test_routes.py
import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from graph_data import BIRI_GRAPH
from algorithms import bfs_shortest_path, dfs_path
from main import resolve_location


class TestBiriRouteFinder(unittest.TestCase):
    def test_graph_is_undirected_and_symmetric(self):
        for node, neighbors in BIRI_GRAPH.items():
            for neighbor in neighbors:
                self.assertIn(
                    node,
                    BIRI_GRAPH[neighbor],
                    f"Missing reverse connection: {neighbor} -> {node}",
                )

    def test_bfs_and_dfs_valid_routes(self):
        bfs_route = bfs_shortest_path(BIRI_GRAPH, "Biri Poblacion Port", "Cawayan")
        dfs_route = dfs_path(BIRI_GRAPH, "Biri Poblacion Port", "Cawayan")

        expected = [
            "Biri Poblacion Port",
            "Talisay (Brgy. Progress)",
            "Princess LJ Hotel & Restaurant",
            "Ahmara's Inn",
            "Basud",
            "Walkbridge (Basud to Cawayan)",
            "Cawayan",
        ]
        self.assertEqual(bfs_route, expected)
        self.assertEqual(dfs_route, expected)

    def test_no_route_exists_on_disconnected_node(self):
        test_graph = {k: list(v) for k, v in BIRI_GRAPH.items()}
        test_graph["Isolated Islet"] = []

        self.assertIsNone(bfs_shortest_path(test_graph, "Biri Poblacion Port", "Isolated Islet"))
        self.assertIsNone(dfs_path(test_graph, "Biri Poblacion Port", "Isolated Islet"))

    def test_resolve_location_validation(self):
        locations = list(BIRI_GRAPH.keys())
        self.assertEqual(resolve_location("1", locations), "Biri Poblacion Port")
        self.assertEqual(resolve_location("biri poblacion port", locations), "Biri Poblacion Port")
        self.assertIsNone(resolve_location("Unknown Place", locations))
        self.assertIsNone(resolve_location("999", locations))


if __name__ == "__main__":
    unittest.main()
