from algorithms import astar, dijkstra
from graph_data import build_graph


def print_locations(locations):
    print("\nAvailable Locations:")
    for idx, name in enumerate(locations, start=1):
        print(f"  {idx}. {name}")


def pick_location(locations, prompt_label):
    while True:
        raw = input(f"{prompt_label} (number or exact name, 'q' to cancel): ").strip()
        if raw.lower() == "q":
            return None
        if raw.isdigit():
            idx = int(raw)
            if 1 <= idx <= len(locations):
                return locations[idx - 1]
            print(f"Please enter a number between 1 and {len(locations)}.")
            continue
        matches = {loc.lower(): loc for loc in locations}
        if raw.lower() in matches:
            return matches[raw.lower()]
        print("Location not found. Check spelling or pick a number from the list.")


def run_search(graph, algo_name, algo_fn, start, goal):
    path, total_dist = algo_fn(graph, start, goal)

    if not path:
        print(f"\n[{algo_name}] No route exists from '{start}' to '{goal}'.")
        return

    route_str = " -> ".join(path)
    print(f"\n[{algo_name}] Shortest route from '{start}' to '{goal}':")
    print(f"  {route_str}")
    print(f"  Total distance: {total_dist} meters")


def run_required_tests(graph):
    print("\n--- Running Required Test Cases ---")
    run_search(graph, "Dijkstra (Member 2)", dijkstra, "Las Navas Public Market", "Municipal Hall")
    run_search(graph, "A* (Member 3)", astar, "Las Navas Public Market", "Municipal Hall")
    run_search(graph, "Dijkstra (No-Route Test)", dijkstra, "Las Navas Public Market", "Brgy. Lumalaog")
    run_search(graph, "A* (No-Route Test)", astar, "Las Navas Public Market", "Brgy. Lumalaog")


def main():
    graph = build_graph()
    locations = sorted(graph.keys())

    while True:
        print("\n=== Las Navas Poblacion Pathfinder ===")
        print("1. List locations")
        print("2. Find route (Dijkstra)")
        print("3. Find route (A*)")
        print("4. Compare both algorithms")
        print("5. Run required test cases (for README)")
        print("6. Exit")

        choice = input("Select an option (1-6): ").strip()
        if choice == "1":
            print_locations(locations)
        elif choice in {"2", "3", "4"}:
            print_locations(locations)
            start = pick_location(locations, "Start location")
            if start is None:
                continue
            goal = pick_location(locations, "Destination location")
            if goal is None:
                continue
            if choice in {"2", "4"}:
                run_search(graph, "Dijkstra", dijkstra, start, goal)
            if choice in {"3", "4"}:
                run_search(graph, "A*", astar, start, goal)
        elif choice == "5":
            run_required_tests(graph)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1-6.")


if __name__ == "__main__":
    main()