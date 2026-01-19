import networkx as nx
import matplotlib.pyplot as plt
import csv
from itertools import combinations

# -----------------------------
# STEP 1: READ CSV FILE
# -----------------------------
transactions = []

with open("transactions.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)  # Skip header line

    for row in reader:
        items = row[1].split()  # Split items by space
        transactions.append(items)

print("\nTransactions Loaded:")
for t in transactions:
    print(t)

# -----------------------------
# STEP 2: CREATE GRAPH
# -----------------------------
G = nx.Graph()

for transaction in transactions:
    # Add nodes
    for item in transaction:
        if not G.has_node(item):
            G.add_node(item)

    # Add edges
    for pair in combinations(transaction, 2):
        if G.has_edge(pair[0], pair[1]):
            G[pair[0]][pair[1]]['weight'] += 1
        else:
            G.add_edge(pair[0], pair[1], weight=1)

# -----------------------------
# STEP 3: SET THRESHOLDS
# -----------------------------
min_support = 0.4
min_confidence = 0.6
total_transactions = len(transactions)

print("\n--- Association Rules ---\n")

# -----------------------------
# STEP 4: GENERATE RULES
# -----------------------------
for edge in G.edges(data=True):
    A = edge[0]
    B = edge[1]
    freq = edge[2]['weight']

    support = freq / total_transactions

    count_A = sum(A in t for t in transactions)
    count_B = sum(B in t for t in transactions)

    conf_A_B = freq / count_A
    conf_B_A = freq / count_B

    if support >= min_support and conf_A_B >= min_confidence:
        print(f"{A} -> {B}")
        print(f"Support: {round(support,2)} | Confidence: {round(conf_A_B,2)}\n")

    if support >= min_support and conf_B_A >= min_confidence:
        print(f"{B} -> {A}")
        print(f"Support: {round(support,2)} | Confidence: {round(conf_B_A,2)}\n")

# -----------------------------
# STEP 5: GRAPH VISUALIZATION AND LINE
# -----------------------------
plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G)
weights = nx.get_edge_attributes(G, 'weight')

nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000)
nx.draw_networkx_edge_labels(G, pos, edge_labels=weights)

plt.title("Graph-Based Association Rule Network (CSV Dataset)")
plt.show()

