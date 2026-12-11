# main.py
from graph_data import BIRI_GRAPH
from algorithms import bfs_shortest_path, dfs_path


def resolve_location(user_input, locations):
    """Matches user input by number or case-insensitive exact location name."""
    cleaned = user_input.strip()
    if cleaned.isdigit():
        idx = int(cleaned) - 1
        if 0 <= idx < len(locations):
            return locations[idx]

    for loc in locations:
        if loc.lower() == cleaned.lower():
            return loc
    return None


def main():
    locations = list(BIRI_GRAPH.keys())

    while True:
        print("\n" + "=" * 62)
        print("      MUNICIPALITY ROUTE FINDER: BIRI, NORTHERN SAMAR")
        print("=" * 62)
        print("Available locations:")
        for i, loc in enumerate(locations, start=1):
            print(f"  {i:2d}. {loc}")

        print("\nEnter the location name or its number (or type 'exit' to quit):")
        start_input = input("Starting point: ").strip()
        if start_input.lower() == "exit":
            break

        dest_input = input("Destination: ").strip()
        if dest_input.lower() == "exit":
            break

        start = resolve_location(start_input, locations)
        destination = resolve_location(dest_input, locations)

        if not start or not destination:
            print("\n[Error] Unknown location entered. Please select from the listed locations.")
            continue

        print("\nChoose an algorithm:")
        print("  1. BFS (Breadth-First Search - fewest segments)")
        print("  2. DFS (Depth-First Search - deep branch exploration)")
        algo_choice = input("> ").strip()

        if algo_choice == "1":
            algo_name = "BFS"
            route = bfs_shortest_path(BIRI_GRAPH, start, destination)
        elif algo_choice == "2":
            algo_name = "DFS"
            route = dfs_path(BIRI_GRAPH, start, destination)
        else:
            print("\n[Error] Invalid algorithm choice. Enter 1 or 2.")
            continue

        print("\n" + "-" * 62)
        if route:
            print(f"Route found using {algo_name} ({len(route) - 1} segment(s)):")
            print(" -> ".join(route))
        else:
            print(f"No route exists between '{start}' and '{destination}'.")
        print("-" * 62)

        again = input("\nSearch another route? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
