import json
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx


ROOT = Path(__file__).resolve().parents[1]
KG_PATH = ROOT / "data" / "processed_cti" / "threat_intel_kg.json"
OUT_PATH = ROOT / "visualizations" / "tikg_visualization.png"


def main() -> None:
    with KG_PATH.open("r", encoding="utf-8") as f:
        kg_data = json.load(f)

    graph = nx.node_link_graph(kg_data)

    plt.figure(figsize=(16, 12))
    pos = nx.spring_layout(graph, k=0.35, iterations=80, seed=42)

    color_map = {
        "THREAT_ACTOR": "#C0392B",
        "MALWARE": "#D35400",
        "TOOL": "#16A085",
        "VULNERABILITY": "#F39C12",
        "TTP": "#2980B9",
        "TARGET": "#7F8C8D",
    }

    node_colors = []
    for _, attrs in graph.nodes(data=True):
        entity_type = attrs.get("type", "UNKNOWN")
        node_colors.append(color_map.get(entity_type, "#BDC3C7"))

    nx.draw_networkx_nodes(graph, pos, node_color=node_colors, node_size=240, alpha=0.9)
    nx.draw_networkx_edges(graph, pos, alpha=0.22, width=0.6)

    # Draw labels only for the highest-degree nodes to keep the figure readable.
    top_nodes = sorted(graph.degree, key=lambda x: x[1], reverse=True)[:40]
    labels = {node: node for node, _ in top_nodes}
    nx.draw_networkx_labels(graph, pos, labels=labels, font_size=7)

    plt.title("Threat Intelligence Knowledge Graph", fontsize=18)
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(OUT_PATH, dpi=300, bbox_inches="tight")
    print(f"Saved visualization to {OUT_PATH}")


if __name__ == "__main__":
    main()
