# Gonzales, Karla Grace

# Las Navas Poblacion road graph. Weights are distances in meters.
# Each road is listed once; the graph below is built two-way automatically.
ROADS = [
    ("D' Turbanada Transport", "Kagang's Hometel", 20),
    ("D' Turbanada Transport", "John Dry Goods Store", 70),
    ("Las Navas Public Market", "D' Turbanada Transport", 30),
    ("Las Navas Public Market", "CloudMart Market", 70),
    ("Las Navas Public Market", "John Dry Goods Store", 60),
    ("Colegio de Las Navas", "Las Navas Sports Complex", 100),
    ("Colegio de Las Navas", "Baddis Venue", 350),
    ("Colegio de Las Navas", "CloudMart Market", 130),
    ("CloudMart Market", "Las Navas Sports Complex", 100),
    ("JMT Market", "Municipal Hall", 40),
    ("JMT Market", "Las Navas Sports Complex", 240),
    ("JMT Market", "Las Navas I Central Elementary School", 150),
    ("Las Navas Sports Complex", "Baddis Venue", 300),
    ("Las Navas Sports Complex", "Las Navas I Central Elementary School", 230),
    ("Las Navas I Central Elementary School", "The River Yards Department Store", 230),
    ("Las Navas I Central Elementary School", "Municipal Hall", 230),
    ("Las Navas I Central Elementary School", "Baddis Venue", 450),
    ("Municipal Hall", "The River Yards Department Store", 170),
    ("Municipal Hall", "Our Lady's Nativity Parish Church", 30),
    ("Municipal Hall", "Kagang's Hometel", 220),
    ("Our Lady's Nativity Parish Church", "The River Yards Department Store", 150),
    ("Our Lady's Nativity Parish Church", "Kagang's Hometel", 290),
    ("Our Lady's Nativity Parish Church", "Rural Health Unit", 270),
    ("Kagang's Hometel", "Rural Health Unit", 130),
    ("Rural Health Unit", "Police Station", 30),
    ("Rural Health Unit", "The River Yards Department Store", 400),
    ("Police Station", "John Dry Goods Store", 180),
]

# Isolated node: no road connects it to the poblacion because the hanging bridge is still under construction (reachable only by boat, which this road-only graph does not model). Used for the "no route exists" test.

ISOLATED = ["Brgy. Lumalaog"]


def build_graph():
    """Return {node: {neighbor: distance_m}}."""
    graph = {}
    for a, b, d in ROADS:
        graph.setdefault(a, {})[b] = d
        graph.setdefault(b, {})[a] = d
    for node in ISOLATED:
        graph[node] = {}
    return graph


graph = build_graph()

if __name__ == "__main__":
    print(len(graph), "nodes,", len(ROADS), "roads")
    for node, nbrs in graph.items():
        print(f"{node}: {nbrs}")
