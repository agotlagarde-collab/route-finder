"""Loads the Pambujan data and builds the graph."""

import json
import os

FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(FOLDER, "municipality_graph.json")

with open(DATA_FILE) as file:
    data = json.load(file)

PLACES = data["places"]
LINKS = data["links"]


def build_graph():
    """Make a dictionary: each place has a list of connected places."""
    graph = {}
    for place in PLACES:
        graph[place] = []

    for first in LINKS:
        for second in LINKS[first]:
            a = PLACES[int(first) - 1]
            b = PLACES[second - 1]
            graph[a].append(b)
            graph[b].append(a)
    return graph
