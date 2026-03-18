import json
import networkx as nx  # type: ignore
import matplotlib.pyplot as plt  # type: ignore
from pathlib import Path

# ===== PATHS =====
LABELED_CTI_DIR = Path("../data/labeled_cti")

# ===== CREATE DIRECTED GRAPH =====
G = nx.MultiDiGraph()

# ===== HELPER: UNIQUE NODE KEY BY TEXT =====
def node_key(entity):
    return f"{entity['type']}::{entity['text']}"

# ===== LOAD ALL LABELED FILES =====
for labeled_file in LABELED_CTI_DIR.glob("*_labeled.json"):
    with open(labeled_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Local mapping from entity ID to global node key
    local_id_to_node = {}

    # ----- ADD NODES -----
    for entity in data["entities"]:
        key = node_key(entity)
        local_id_to_node[entity["id"]] = key

        if not G.has_node(key):
            G.add_node(
                key,
                label=entity["text"],
                type=entity["type"]
            )

    # ----- ADD EDGES -----
    for rel in data["relations"]:
        src_id = rel["source_id"]
        tgt_id = rel["target_id"]

        if src_id == tgt_id:
            continue  # skip self-loops

        src_key = local_id_to_node.get(src_id)
        tgt_key = local_id_to_node.get(tgt_id)

        if src_key and tgt_key:
            # Use semantic relation as the actual edge type
            relation_type = rel["relation"]

            # Add edge with relation type as key (for proper Neo4j export)
            G.add_edge(
                src_key,
                tgt_key,
                key=relation_type,
                **{"_rel_type": relation_type}
            )

def prepare_graph_for_neo4j(graph: nx.MultiDiGraph):
    for u, v, k, data in graph.edges(keys=True, data=True):
        rel_type = data.get("_rel_type")
        data.clear()
        if rel_type:
            data["relation"] = rel_type
        else:
            data["relation"] = "RELATED"

prepare_graph_for_neo4j(G)

# ===== GRAPH SUMMARY =====
print("=== Combined Threat Intelligence Knowledge Graph ===")
print(f"Total nodes: {G.number_of_nodes()}")
print(f"Total edges: {G.number_of_edges()}")

# Print sample nodes
print("\nSample Nodes:")
for i, (node, attrs) in enumerate(G.nodes(data=True)):
    if i >= 10:
        break
    print(node, attrs)


# Print sample edges
print("\nSample Edges:")
for i, (src, tgt, attrs) in enumerate(G.edges(data=True)):
    if i >= 10:
        break
    print(f"{src} -> {tgt} ({attrs.get('relation')})")

# ===== STEP 5A: ENTITY CONSOLIDATION – PRUNE GENERIC / REFERENCE NODES =====

# Nodes to prune based on heuristics
PRUNE_KEYWORDS = [
    "owasp",
    "cwe",
    "top 10",
    "top 25",
    "tools",          # overly generic
    "adversaries"     # generic actor
]

nodes_to_remove = []

for node, attrs in G.nodes(data=True):
    label = attrs.get("label", "").lower()

    for kw in PRUNE_KEYWORDS:
        if kw in label:
            nodes_to_remove.append(node)
            break

# Remove nodes
for node in nodes_to_remove:
    if G.has_node(node):
        G.remove_node(node)


print("\n=== STEP 5A: GRAPH AFTER PRUNING ===")
print(f"Nodes after pruning: {G.number_of_nodes()}")
print(f"Edges after pruning: {G.number_of_edges()}")

# ===== STEP 5B-1: SEMANTIC CONSOLIDATION (TEXT NORMALIZATION) =====

def normalize_label(text: str) -> str:
    """
    Normalize entity labels to enable semantic merging.
    """
    return (
        text.lower()
        .replace("-", " ")
        .replace("_", " ")
        .strip()
    )

# Build normalization map
normalized_map = {}

for node, attrs in list(G.nodes(data=True)):
    original_label = attrs.get("label", "")
    norm_label = normalize_label(original_label)
    node_type = attrs.get("type", "")

    canonical_key = f"{node_type}::{norm_label}"

    if canonical_key not in normalized_map:
        normalized_map[canonical_key] = node
    else:
        # Merge duplicate node into canonical node
        canonical_node = normalized_map[canonical_key]

        # Redirect incoming edges
        for src, _, edge_attrs in list(G.in_edges(node, data=True)):
            G.add_edge(src, canonical_node, **edge_attrs)

        # Redirect outgoing edges
        for _, tgt, edge_attrs in list(G.out_edges(node, data=True)):
            G.add_edge(canonical_node, tgt, **edge_attrs)

        # Remove duplicate node
        G.remove_node(node)


print("\n=== STEP 5B: GRAPH AFTER SEMANTIC CONSOLIDATION ===")
print(f"Nodes after consolidation: {G.number_of_nodes()}")
print(f"Edges after consolidation: {G.number_of_edges()}")

# ===== STEP 5C: DEGREE-BASED PRUNING (LOW-VALUE NODES) =====

# Define minimum degree threshold
MIN_DEGREE = 2  # nodes with degree < 2 will be removed

low_degree_nodes = [
    node for node, degree in dict(G.degree()).items()
    if degree < MIN_DEGREE
]

for node in low_degree_nodes:
    if G.has_node(node):
        G.remove_node(node)


print("\n=== STEP 5C: GRAPH AFTER DEGREE-BASED PRUNING ===")
print(f"Nodes after degree pruning: {G.number_of_nodes()}")
print(f"Edges after degree pruning: {G.number_of_edges()}")

# ===== STEP 6A: EXPORT CLEANED KNOWLEDGE GRAPH =====

EXPORT_DIR = Path("../data/processed_cti")
EXPORT_DIR.mkdir(parents=True, exist_ok=True)

# Export as GraphML (recommended for Neo4j & analysis)
graphml_path = EXPORT_DIR / "threat_intel_kg.graphml"
nx.write_graphml(G, graphml_path)

# Optional: Export as JSON (node-link format)
json_path = EXPORT_DIR / "threat_intel_kg.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(nx.node_link_data(G), f, indent=2)

print("\n=== STEP 6A: GRAPH EXPORTED ===")
print(f"GraphML saved to: {graphml_path}")
print(f"JSON saved to: {json_path}")

# ===== STEP 6B: EXPORT GRAPH AS CYPHER (NEO4J-RECOMMENDED) =====

cypher_path = EXPORT_DIR / "threat_intel_kg.cypher"

def sanitize_id(text: str) -> str:
    return (
        text.replace("::", "_")
        .replace(" ", "_")
        .replace("-", "_")
        .replace("/", "_")
        .lower()
    )

with open(cypher_path, "w", encoding="utf-8") as f:
    # ---- CREATE NODES ----
    for node, attrs in G.nodes(data=True):
        node_id = sanitize_id(node)
        node_type = attrs.get("type", "ENTITY")
        label = attrs.get("label", "")

        f.write(
            f"MERGE (n:{node_type} "
            f"{{id:'{node_id}', label:'{label}', type:'{node_type}'}});\n"
        )

    f.write("\n")

    # ---- CREATE RELATIONSHIPS ----
    for src, tgt, attrs in G.edges(data=True):
        src_id = sanitize_id(src)
        tgt_id = sanitize_id(tgt)
        rel_type = attrs.get("relation", "RELATED")

        f.write(
            f"MATCH (a {{id:'{src_id}'}}), (b {{id:'{tgt_id}'}})\n"
            f"MERGE (a)-[:{rel_type}]->(b);\n"
        )

print(f"Cypher saved to: {cypher_path}")

# ===== VISUALIZE GRAPH =====
plt.figure(figsize=(14, 10))
pos = nx.spring_layout(G, seed=42, k=0.8)

nx.draw(
    G,
    pos,
    with_labels=False,
    node_size=1200,
    node_color="lightblue",
    arrows=True
)

edge_labels = nx.get_edge_attributes(G, "relation")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7)

plt.title("Combined Threat Intelligence Knowledge Graph (All CTI Files)")
plt.show()