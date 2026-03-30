import heapq

# --- 1. DATA: THE MAP ---
graph = {
    'Warehouse': [('North_Station', 5), ('South_Station', 3)],
    'North_Station': [('City_Center', 4)],
    'South_Station': [('City_Center', 10), ('Suburb_East', 2)],
    'Suburb_East': [('City_Center', 3)],
    'City_Center': []
}

estimates = {
    'Warehouse': 8, 'North_Station': 4, 'South_Station': 6, 'Suburb_East': 3, 'City_Center': 0
}

# --- 2. THE BRAIN ---


def find_delivery_route(start, goal):
    queue = [(0 + estimates[start], 0, start, [start])]
    visited = set()

    while queue:
        (f, cost, current, path) = heapq.heappop(queue)
        if current == goal:
            return path, cost
        if current not in visited:
            visited.add(current)
            for neighbor, dist in graph.get(current, []):
                heapq.heappush(queue, (cost + dist + estimates.get(neighbor,
                               0), cost + dist, neighbor, path + [neighbor]))
    return None, 0

# --- 3. THE IMPROVED INTERFACE ---


def start_app():
    print("--- 🚚 AI Delivery Router (Type 'exit' to quit) ---")
    locations = list(estimates.keys())

    while True:
        print(f"\nAvailable: {', '.join(locations)}")
        destination = input("Enter destination: ").strip()

        # Allow the user to quit gracefully
        if destination.lower() == 'exit':
            print("Shutting down... Goodbye!")
            break

        # Check for typos
        if destination not in estimates:
            print(
                f"❌ '{destination}' isn't on the map. Check your spelling/capitalization!")
            continue

        # If spelling is correct, calculate
        route, distance = find_delivery_route('Warehouse', destination)

        if route:
            print(f"✅ Route: {' -> '.join(route)} ({distance} km)")
        else:
            print("❌ No path found.")


if __name__ == "__main__":
    start_app()
