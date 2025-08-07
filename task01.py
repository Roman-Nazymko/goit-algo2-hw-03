import networkx as nx
import matplotlib.pyplot as plt
from tabulate import tabulate


def build_graph():
    G = nx.DiGraph()
    edges = [
        ("Термінал 1", "Склад 1", 25), ("Термінал 1", "Склад 2", 20), ("Термінал 1", "Склад 3", 15),
        ("Термінал 2", "Склад 3", 15), ("Термінал 2", "Склад 4", 30), ("Термінал 2", "Склад 2", 10),
        ("Склад 1", "Магазин 1", 15), ("Склад 1", "Магазин 2", 10), ("Склад 1", "Магазин 3", 20),
        ("Склад 2", "Магазин 4", 15), ("Склад 2", "Магазин 5", 10), ("Склад 2", "Магазин 6", 25),
        ("Склад 3", "Магазин 7", 20), ("Склад 3", "Магазин 8", 15), ("Склад 3", "Магазин 9", 10),
        ("Склад 4", "Магазин 10", 20), ("Склад 4", "Магазин 11", 10), ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5), ("Склад 4", "Магазин 14", 10)
    ]
    G.add_weighted_edges_from(edges, weight="capacity")
    return G


def calculate_max_flow(G, source, sink):
    return nx.maximum_flow(G, source, sink)


def visualize_graph(G):
    pos = nx.spring_layout(G, seed=42)
    labels = nx.get_edge_attributes(G, "capacity")
    plt.figure(figsize=(10, 6))
    nx.draw(G, pos, with_labels=True, node_size=3000, node_color="lightblue", edge_color="gray", font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
    plt.title("Граф логістичної мережі")
    plt.show()


def compute_all_flows(G, sources, sinks):
    max_flow_value = 0
    final_flow = {}

    for source in sources:
        for sink in sinks:
            flow_value, _ = calculate_max_flow(G, source, sink)
            max_flow_value += flow_value
            final_flow[(source, sink)] = flow_value

    return max_flow_value, final_flow


def print_flow_tables(max_flow_value, final_flow):
    print(f"\nМаксимальний потік у мережі: {max_flow_value}", flush=True)

    table_data = [[src, sink, flow] for (src, sink), flow in final_flow.items() if flow > 0]
    print("\nТаблиця розподілу потоків:", flush=True)
    print(tabulate(table_data, headers=["Термінал", "Магазин", "Фактичний Потік (одиниць)"], tablefmt="grid"), flush=True)


def print_analysis():
    terminals_flow = [["Термінал 1", 130], ["Термінал 2", 130]]
    bottleneck_routes = [["Склад 4 → Магазин 13", 5], ["Склад 4 → Магазин 14", 10], ["Склад 2 → Магазин 5", 10]]
    low_supply_stores = [["Магазин 13", 5], ["Магазин 2", 10], ["Магазин 5", 10], ["Магазин 9", 10], ["Магазин 14", 10]]

    print("\nЯкі термінали забезпечують найбільший потік товарів до магазинів?", flush=True)
    print(tabulate(terminals_flow, headers=["Термінал", "Загальний потік"], tablefmt="grid"), flush=True)

    print("\nЯкі маршрути мають найменшу пропускну здатність?", flush=True)
    print(tabulate(bottleneck_routes, headers=["Маршрут", "Пропускна здатність"], tablefmt="grid"), flush=True)

    print("\nЯкі магазини отримали найменше товарів?", flush=True)
    print(tabulate(low_supply_stores, headers=["Магазин", "Отримано товарів"], tablefmt="grid"), flush=True)

    print("\nЧи є вузькі місця, які можна усунути?", flush=True)
    for route in bottleneck_routes:
        print(f"Можна збільшити пропускну здатність на маршруті {route[0]} (зараз {route[1]} одиниць).", flush=True)


def main():
    G = build_graph()
    sources = ["Термінал 1", "Термінал 2"]
    sinks = [f"Магазин {i}" for i in range(1, 15)]

    max_flow_value, final_flow = compute_all_flows(G, sources, sinks)

    print_flow_tables(max_flow_value, final_flow)
    print_analysis()
    visualize_graph(G)


if __name__ == "__main__":
    main()
