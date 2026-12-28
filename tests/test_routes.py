"""Simple tests. Run: python tests/test_routes.py"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algorithms import bfs, dfs
from graph import PLACES, build_graph


def check(name, passed):
    if passed:
        print("PASSED:", name)
    else:
        print("FAILED:", name)


def is_valid(graph, route, start, goal):
    if route is None or route[0] != start or route[len(route) - 1] != goal:
        return False
    for i in range(len(route) - 1):
        if route[i + 1] not in graph[route[i]]:
            return False
    return True


graph = build_graph()
start = "Sixto Balanquit Boulevard"
goal = "Blanca Street"

check("20 places", len(PLACES) == 20)
check("BFS route is valid", is_valid(graph, bfs(graph, start, goal), start, goal))
check("DFS route is valid", is_valid(graph, dfs(graph, start, goal), start, goal))
check("BFS has 2 connections", len(bfs(graph, start, goal)) - 1 == 2)

# Disconnect the Public Market to test the no-route case.
market = "Pambujan Public Market"
for place in graph:
    if market in graph[place]:
        graph[place].remove(market)
graph[market] = []

check("BFS finds no route", bfs(graph, PLACES[0], market) is None)
check("DFS finds no route", dfs(graph, PLACES[0], market) is None)
