"""
Pambujan Route Finder
Poblacion, Pambujan, Northern Samar

Run this file: python main.py
"""

from algorithms import bfs, dfs
from graph import PLACES, build_graph


def show_places():
    print("\nPLACES AND STREETS")
    for i in range(len(PLACES)):
        print(i + 1, "-", PLACES[i])


def ask_place(message):
    """Accept a number or a full name. Repeat until it is known."""
    while True:
        answer = input(message).strip().lower()

        for i in range(len(PLACES)):
            if answer == str(i + 1) or answer == PLACES[i].lower():
                return PLACES[i]

        print("Unknown location. Try again.")


def show_route(name, route):
    print("\n--- " + name + " ---")
    if route is None:
        print("No route exists between these locations.")
        return

    for i in range(len(route)):
        print("  Step", i + 1, ":", route[i])
    print("  Total connections:", len(route) - 1)


def find_route(graph):
    show_places()
    start = ask_place("\nFrom: ")
    goal = ask_place("To: ")

    choice = ""
    while choice != "1" and choice != "2" and choice != "3":
        choice = input("Algorithm (1=BFS, 2=DFS, 3=Both): ").strip()

    if choice == "1" or choice == "3":
        show_route("BFS", bfs(graph, start, goal))
    if choice == "2" or choice == "3":
        show_route("DFS", dfs(graph, start, goal))


def no_route_demo():
    """Build a separate graph, disconnect the Public Market, then search."""
    market = "Pambujan Public Market"
    test = build_graph()

    for place in test:
        if market in test[place]:
            test[place].remove(market)
    test[market] = []

    print("\nDEMO: Public Market is temporarily disconnected.")
    show_route("BFS", bfs(test, PLACES[0], market))
    show_route("DFS", dfs(test, PLACES[0], market))


def main():
    graph = build_graph()

    while True:
        print("\n===== PAMBUJAN ROUTE FINDER =====")
        print("1. Find a route")
        print("2. Show places")
        print("3. No-route demo")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            find_route(graph)
        elif choice == "2":
            show_places()
        elif choice == "3":
            no_route_demo()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
