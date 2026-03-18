import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RESULTS_PATH = ROOT / "results" / "variant_comparison.json"
OUT_PATH = ROOT / "visualizations" / "rag_comparison.png"


def main() -> None:
    with RESULTS_PATH.open("r", encoding="utf-8") as f:
        results = json.load(f)

    df = pd.DataFrame(results)

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # Entity recall by variant
    entity = df.groupby("variant")["entity_recall"].mean().sort_values(ascending=False)
    entity.plot(kind="bar", ax=axes[0], color="#1F77B4")
    axes[0].set_title("Average Entity Recall")
    axes[0].set_ylim(0, 1.0)
    axes[0].set_ylabel("Recall")

    # Latency by variant
    latency = df.groupby("variant")["latency"].mean().sort_values()
    latency.plot(kind="bar", ax=axes[1], color="#E67E22")
    axes[1].set_title("Average Latency")
    axes[1].set_ylabel("Seconds")

    # Hedging rate by variant
    hedging = df.groupby("variant")["has_hedging"].mean().sort_values()
    (hedging * 100).plot(kind="bar", ax=axes[2], color="#C0392B")
    axes[2].set_title("Hedging Rate")
    axes[2].set_ylabel("Percentage")

    plt.tight_layout()
    plt.savefig(OUT_PATH, dpi=300, bbox_inches="tight")
    print(f"Saved plot to {OUT_PATH}")


if __name__ == "__main__":
    main()
