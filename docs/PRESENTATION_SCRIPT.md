# Presentation Script (25 Minutes)

## Slide 1: Title (30 sec)
- Graph-Based RAG for Cyber Threat Intelligence Analysis
- Team intro and date

## Slide 2: Problem Statement (2 min)
- CTI reports are dense and unstructured
- Manual extraction is slow and error-prone
- Need: explainable and fast analyst support

## Slide 3: Architecture (3 min)
- Data ingestion from MITRE ATT&CK reports
- Entity/relation extraction -> knowledge graph
- Multi-variant RAG retrieval and answer generation
- Agentic routing + optional validator

## Slide 4: Dataset and KG (2 min)
- 60 CTI documents
- 151 nodes and 174 relationships in Neo4j
- Entity types: THREAT_ACTOR, MALWARE, TOOL, VULNERABILITY, TTP, TARGET

## Slide 5: Variant Comparison Setup (2 min)
- Baseline, Vector-Only, Graph-Only, Hybrid-Parallel, Agentic, Agentic+Validator
- 10 curated test questions
- Metrics: entity recall, latency, lexical similarity, hedging rate

## Slide 6: Results Highlights (4 min)
- Best recall: Hybrid-Parallel and Agentic (0.90)
- Fastest: Graph-Only (0.26s)
- Best lexical similarity: Vector-Only (0.196)
- Trade-off: Agentic improves recall but adds latency

## Slide 7: Live Demo (6 min)
- Demo query 1: "What tools are used in phishing campaigns?"
- Demo query 2: "What does APT29 use in its campaign?"
- Demo query 3: "How is process injection related to defense evasion?"
- Show routing strategy and retrieved context in Streamlit

## Slide 8: Lessons Learned (2 min)
- Hybrid retrieval boosts answer coverage
- Pure graph is fast but misses conceptual depth
- Validator needs stricter thresholds or harder prompts to trigger corrections

## Slide 9: Future Work (2 min)
- Real-time CTI feeds (STIX/TAXII)
- Better embeddings for cyber terminology
- Human feedback loop for KG refinement

## Slide 10: Q and A (2 min)
- Keep backup screenshots and pre-recorded demo ready

## Demo Safety Checklist
- Export `GROQ_API_KEY`
- Ensure Neo4j is running and loaded
- Keep `results/variant_comparison_summary.json` open for reference
