# Cyber Threat RAG Pipeline

Graph-based and agentic Retrieval-Augmented Generation (RAG) pipeline for Cyber Threat Intelligence (CTI), built on MITRE ATT&CK technique content.

This project supports:
- Data collection from MITRE ATT&CK
- LLM-based entity and relation extraction
- Knowledge graph construction and Neo4j loading
- Multiple RAG variants (baseline, graph-only, vector-only, hybrid, agentic)
- Evaluation framework with comparative metrics
- Streamlit demo dashboard for interactive analysis

---

## 1. What This Project Does

The pipeline transforms unstructured CTI text into both:
- A **structured knowledge graph** (entities + relationships)
- A **vector retrieval index** (semantic TF-IDF chunks)

Then it answers CTI questions using one of several retrieval strategies:
- **Baseline**: graph-first, vector fallback
- **Graph-only**: graph facts only
- **Vector-only**: semantic document retrieval only
- **Hybrid-parallel**: graph + vector together
- **Agentic**: query analyzer + router
- **Agentic + Validator**: agentic with self-correction loop

---

## 2. Repository Structure

```text
rag_threat_intel/
├── README.md
├── PROJECT_WORKFLOW.md
├── streamlit_app.py
├── requirements.txt
├── data/
│   ├── raw_cti/              # scraped MITRE technique text files
│   ├── labeled_cti/          # LLM-extracted entity/relation JSON
│   ├── processed_cti/        # graph exports (GraphML/JSON/Cypher)
│   └── evaluation/           # benchmark questions
├── docs/
├── notebooks/
├── results/                  # evaluation outputs
├── schemas/                  # JSON schemas
├── src/
│   ├── scrape_mitre.py
│   ├── label_generation.py
│   ├── build_kg.py
│   ├── load_neo4j.py
│   ├── neo4j_retriever.py
│   ├── vector_retriever.py
│   ├── rag_generator.py
│   ├── evaluator.py
│   ├── run_evaluation.py
│   ├── run_agentic_evaluation.py
│   ├── agentic_rag.py
│   ├── agents/
│   │   ├── query_analyzer.py
│   │   ├── retrieval_router.py
│   │   └── validator.py
│   └── variants/
│       ├── baseline_rag.py
│       ├── graph_only_rag.py
│       ├── vector_only_rag.py
│       └── hybrid_parallel_rag.py
└── visualizations/
```

---

## 3. Architecture Overview

### Stage A: CTI ingestion
1. `src/scrape_mitre.py` downloads and cleans MITRE ATT&CK technique pages.
2. Saves each technique as a `.txt` file in `data/raw_cti/`.

### Stage B: Information extraction
1. `src/label_generation.py` sends CTI text to Groq LLM.
2. Extracts entities and relations into `*_labeled.json` files.

### Stage C: Knowledge graph build
1. `src/build_kg.py` merges all labeled files into a directed multi-graph.
2. Performs consolidation and pruning.
3. Exports:
   - `data/processed_cti/threat_intel_kg.graphml`
   - `data/processed_cti/threat_intel_kg.json`
   - `data/processed_cti/threat_intel_kg.cypher`

### Stage D: Retrieval and generation
- Graph retrieval: `src/neo4j_retriever.py`
- Vector retrieval: `src/vector_retriever.py`
- Generation: `src/rag_generator.py` / variant-specific generators

### Stage E: Agentic orchestration
- `src/agents/query_analyzer.py`: classify query type
- `src/agents/retrieval_router.py`: choose retrieval strategy
- `src/agents/validator.py`: quality check and optional self-correction
- `src/agentic_rag.py`: full orchestrator

### Stage F: Evaluation + dashboard
- `src/run_evaluation.py`: baseline metrics
- `src/run_agentic_evaluation.py`: cross-variant comparison
- `streamlit_app.py`: interactive dashboard and result visualization

---

## 4. Setup

### 4.1 Prerequisites
- Python 3.10+
- Neo4j (local instance, Bolt enabled)
- A valid Groq API key

### 4.2 Create and activate virtual environment
From project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4.3 Install dependencies
```bash
pip install -r requirements.txt
```

### 4.4 Environment variables
Set required credentials before running the pipeline:

```bash
export GROQ_API_KEY="your_groq_api_key"
export NEO4J_URI="bolt://127.0.0.1:7687"
export NEO4J_USER="neo4j"
export NEO4J_PASSWORD="your_neo4j_password"
```

Note: Some scripts currently define Neo4j defaults in code. If your local values differ, update those scripts or set matching credentials.

---

## 5. End-to-End Run Guide

Run these from the project root unless stated otherwise.

### Step 1: Scrape MITRE ATT&CK text
```bash
cd src
python scrape_mitre.py
cd ..
```

Output: CTI files in `data/raw_cti/`.

### Step 2: Generate labeled CTI JSON
```bash
cd src
python label_generation.py
cd ..
```

Output: labeled files in `data/labeled_cti/`.

### Step 3: Build the knowledge graph
```bash
cd src
python build_kg.py
cd ..
```

Output: graph exports in `data/processed_cti/`.

### Step 4: Load graph into Neo4j
```bash
cd src
python load_neo4j.py
cd ..
```

### Step 5: Run baseline evaluation
```bash
cd src
python run_evaluation.py
cd ..
```

Output:
- `results/baseline_evaluation.json`
- `results/baseline_summary.json`

### Step 6: Run full variant comparison
```bash
cd src
python run_agentic_evaluation.py
cd ..
```

Output:
- `results/variant_comparison.json`
- `results/variant_comparison_summary.json`

### Step 7: Launch dashboard
```bash
streamlit run streamlit_app.py
```

---

## 6. RAG Variants Included

- `baseline`: graph-first fallback to vector
- `graph_only`: only Neo4j facts
- `vector_only`: only TF-IDF semantic chunks
- `hybrid_parallel`: merge graph and vector contexts
- `agentic`: analyzer + router driven strategy selection
- `agentic_validated`: agentic + validation/self-correction

---

## 7. Evaluation Metrics

The project computes metrics such as:
- Entity recall
- Lexical similarity to reference answers
- Latency
- Hedging indicators
- (Optional) LLM-judge faithfulness/relevance

Results are persisted to JSON in `results/` for reproducibility and visualization.

---

## 8. Tech Stack

- Python
- Groq LLM API
- Neo4j
- NetworkX
- scikit-learn (TF-IDF + cosine similarity)
- Streamlit + Plotly + Pandas
- BeautifulSoup + Requests

---

## 9. Known Limitations

- Several scripts still use script-local path assumptions (expecting execution from `src/`).
- Neo4j settings are not fully centralized in one config file.
- Vector retrieval is TF-IDF based (not dense embeddings).
- Evaluation quality depends on coverage and quality of labeled CTI data.

---

## 10. Suggested Improvements

- Centralize configuration via `.env` + one config module
- Replace TF-IDF with embedding-based retriever
- Add unit/integration tests and CI
- Add retry/backoff logic for API rate limits
- Add stronger graph entity normalization and deduplication

---

## 11. Academic / Demo Context

This repository appears structured as a mini-project for comparing graph-centric and agentic RAG approaches in the cybersecurity domain.

If you are presenting this project, include:
- RAG architecture diagram
- Variant comparison table from `results/variant_comparison_summary.json`
- Streamlit live demo run

---

## 12. License

No license file is currently present. Add a license (for example MIT/Apache-2.0) before public reuse.
