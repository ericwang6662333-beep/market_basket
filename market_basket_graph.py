import itertools
import pandas as pd


class MarketBasketGraph:
    def __init__(self):
        self.graph = {}

    def add_transaction(self, transaction):
        unique_items = list(set(transaction))
        for item_a, item_b in itertools.combinations(unique_items, 2):
            self._add_edge(item_a, item_b)

    def _add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = {}
        if v not in self.graph[u]:
            self.graph[u][v] = 0
        self.graph[u][v] += 1

        if v not in self.graph:
            self.graph[v] = {}
        if u not in self.graph[v]:
            self.graph[v][u] = 0
        self.graph[v][u] += 1

    def get_recommendations(self, item, top_n=3):
        if item not in self.graph:
            return []
        neighbors = self.graph[item]
        sorted_neighbors = sorted(neighbors.items(), key=lambda x: x[1], reverse=True)
        return sorted_neighbors[:top_n]

    def get_top_bundles(self, top_n=3):
        all_edges = []
        seen_pairs = set()

        for node_a, neighbors in self.graph.items():
            for node_b, weight in neighbors.items():
                pair = tuple(sorted((node_a, node_b)))

                if pair not in seen_pairs:
                    all_edges.append((pair, weight))
                    seen_pairs.add(pair)

        sorted_bundles = sorted(all_edges, key=lambda x: x[1], reverse=True)
        return sorted_bundles[:top_n]

    def check_connection(self, item_a, item_b):
        if item_a in self.graph and item_b in self.graph[item_a]:
            return self.graph[item_a][item_b]
        return 0


if __name__ == "__main__":
    csv_file = 'Supermarket_dataset_PAI.csv'

    try:
        df = pd.read_csv(csv_file)
        df.columns = df.columns.str.strip()
        transactions = df.groupby(['Member_number', 'Date'])['itemDescription'].apply(list).tolist()
        print(f"Successfully processed {len(transactions)} transactions.")

    except FileNotFoundError:
        print(f"Error: File '{csv_file}' not found.")
        exit()
    except Exception as e:
        print(f"An error occurred: {e}")
        exit()

    market = MarketBasketGraph()
    print("Initializing Market Graph...")

    for t in transactions:
        market.add_transaction(t)

    print(f"Graph built successfully. Total nodes: {len(market.graph)}")

    while True:
        print("\n" + "=" * 40)
        print("   MARKET BASKET ANALYSIS TOOL")
        print("=" * 40)

        user_input = input("Enter an item to get recommendations (or 'q' to quit): ").strip()

        if user_input.lower() == 'q':
            break

        recommendations = market.get_recommendations(user_input)

        if recommendations:
            print(f"Found {len(recommendations)} associations for '{user_input}':")
            for item, freq in recommendations:
                print(f"  -> Customers who buy '{user_input}' also buy '{item}' (Frequency: {freq})")
        else:
            print(f"No recommendations found for '{user_input}'.")
