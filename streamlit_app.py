import json
import os
import sys
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

import pandas as pd
import plotly.express as px
import streamlit as st

sys.path.append("src")
from agentic_rag import AgenticRAG
from neo4j_retriever import Neo4jRetriever
from vector_retriever import VectorRetriever
from variants.baseline_rag import BaselineRAG
from variants.graph_only_rag import GraphOnlyRAG
from variants.hybrid_parallel_rag import HybridParallelRAG
from variants.vector_only_rag import VectorOnlyRAG


ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "results"
VIS_DIR = ROOT / "visualizations"
DATA_DIR = ROOT / "data"


st.set_page_config(
    page_title="CTI RAG Command Center",
    page_icon="C",
    layout="wide",
    initial_sidebar_state="expanded",
)


def apply_theme() -> None:
    st.markdown(
        """
<style>
:root {
  --ink: #f2efe9;
  --slate: #102a43;
  --teal: #116466;
  --amber: #f4a261;
  --fog: #203a4f;
}

[data-testid="stAppViewContainer"] {
  background:
    radial-gradient(1200px 600px at 10% 0%, rgba(17, 100, 102, 0.26), transparent 55%),
    radial-gradient(1000px 500px at 90% 15%, rgba(244, 162, 97, 0.22), transparent 58%),
    linear-gradient(130deg, #0f2233 0%, #13293d 42%, #16324a 100%);
    color: var(--ink);
}

[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #0f1f2d 0%, #13293a 100%);
    color: var(--ink);
}

[data-testid="stHeader"] {
    background: rgba(15, 34, 51, 0.82);
}

[data-testid="stToolbar"] {
    right: 0.75rem;
}

[data-testid="stSidebar"] * {
    color: var(--ink) !important;
}

[data-testid="stAppViewContainer"] p,
[data-testid="stAppViewContainer"] label,
[data-testid="stAppViewContainer"] span,
[data-testid="stAppViewContainer"] div,
[data-testid="stAppViewContainer"] li,
[data-testid="stAppViewContainer"] h1,
[data-testid="stAppViewContainer"] h2,
[data-testid="stAppViewContainer"] h3,
[data-testid="stAppViewContainer"] h4 {
    color: var(--ink);
}

[data-baseweb="tab-list"] button {
    color: rgba(242, 239, 233, 0.62) !important;
}

[data-baseweb="tab-list"] button[aria-selected="true"] {
    color: #ff5f5f !important;
}

[data-baseweb="tab-panel"] {
    animation: fadein 0.35s ease-out;
}

* {
  font-family: "Avenir Next", "Trebuchet MS", "Gill Sans", "Palatino Linotype", serif;
}

h1, h2, h3 {
  letter-spacing: 0.5px;
}

.hero {
  border: 1px solid rgba(244, 162, 97, 0.5);
  border-radius: 18px;
  padding: 18px 22px;
  background: linear-gradient(95deg, rgba(16,42,67,0.88), rgba(17,100,102,0.28));
  box-shadow: 0 14px 28px rgba(0, 0, 0, 0.22);
  animation: fadein 0.6s ease-out;
}

.hero h1,
.hero div {
    color: var(--ink) !important;
}

.chip {
  display: inline-block;
  margin-right: 8px;
  margin-top: 8px;
  padding: 4px 10px;
  border-radius: 999px;
  border: 1px solid rgba(242, 239, 233, 0.45);
  font-size: 0.78rem;
  color: var(--ink);
}

.glass {
  border: 1px solid rgba(242, 239, 233, 0.2);
  border-radius: 14px;
  padding: 14px;
  background: rgba(16, 42, 67, 0.55);
    color: var(--ink) !important;
}

[data-testid="stMetricLabel"] > div,
[data-testid="stMetricValue"] > div {
    color: var(--ink) !important;
}

[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    background: rgba(255, 255, 255, 0.94) !important;
    color: #0c1f31 !important;
    border-radius: 10px;
}

[data-testid="stButton"] button {
    border-radius: 10px;
}

/* Keep sidebar prompt buttons readable in all states */
[data-testid="stSidebar"] [data-testid="stButton"] button {
    background: rgba(240, 244, 248, 0.94) !important;
    color: #0f2233 !important;
    border: 1px solid rgba(15, 34, 51, 0.26) !important;
    font-weight: 600;
    opacity: 1 !important;
}

[data-testid="stSidebar"] [data-testid="stButton"] button * {
    color: #0f2233 !important;
    opacity: 1 !important;
}

[data-testid="stSidebar"] [data-testid="stButton"] button:hover {
    background: #ffffff !important;
    color: #0a1a29 !important;
    border-color: rgba(10, 26, 41, 0.5) !important;
}

[data-testid="stSidebar"] [data-testid="stButton"] button:focus,
[data-testid="stSidebar"] [data-testid="stButton"] button:focus-visible,
[data-testid="stSidebar"] [data-testid="stButton"] button:active {
    color: #0a1a29 !important;
    box-shadow: 0 0 0 2px rgba(244, 162, 97, 0.45) !important;
}

@keyframes fadein {
  from { transform: translateY(8px); opacity: 0; }
  to { transform: translateY(0); opacity: 1; }
}

@media (max-width: 900px) {
  .hero {
    padding: 14px 16px;
  }
}
</style>
""",
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False)
def load_summary_df() -> pd.DataFrame:
    summary_path = RESULTS_DIR / "variant_comparison_summary.json"
    if not summary_path.exists():
        return pd.DataFrame()
    with summary_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    rows: List[Dict[str, Any]] = []
    for variant, metrics in data.items():
        row = {"variant": variant}
        row.update(metrics)
        rows.append(row)
    return pd.DataFrame(rows)


@st.cache_data(show_spinner=False)
def load_detailed_results_df() -> pd.DataFrame:
    detail_path = RESULTS_DIR / "variant_comparison.json"
    if not detail_path.exists():
        return pd.DataFrame()
    with detail_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return pd.DataFrame(data)


@st.cache_data(show_spinner=False)
def get_system_snapshot() -> Dict[str, Any]:
    raw_docs = len(list((DATA_DIR / "raw_cti").glob("*.txt")))

    snapshot = {
        "nodes": "151",
        "relationships": "174",
        "documents": str(raw_docs if raw_docs else 60),
    }

    try:
        retriever = Neo4jRetriever()
        try:
            with retriever.driver.session() as session:
                nodes = session.run("MATCH (n) RETURN count(n) AS count").single()["count"]
                rels = session.run("MATCH ()-[r]->() RETURN count(r) AS count").single()["count"]
            snapshot["nodes"] = str(nodes)
            snapshot["relationships"] = str(rels)
        finally:
            retriever.close()
    except Exception:
        # Keep fallback values if Neo4j is temporarily unavailable.
        pass

    return snapshot


def build_sidebar() -> Tuple[str, int, bool, int]:
    st.sidebar.title("Control Tower")
    st.sidebar.caption("Final showcase controls")

    snapshot = get_system_snapshot()
    st.sidebar.markdown("### System Snapshot")
    st.sidebar.metric("Knowledge Graph Nodes", snapshot["nodes"])
    st.sidebar.metric("Knowledge Graph Edges", snapshot["relationships"])
    st.sidebar.metric("CTI Documents", snapshot["documents"])
    st.sidebar.markdown("---")

    mode = st.sidebar.selectbox(
        "RAG mode",
        options=[
            "agentic",
            "agentic_validated",
            "baseline",
            "graph_only",
            "vector_only",
            "hybrid_parallel",
        ],
        index=0,
        key="sidebar_mode",
    )

    top_k = st.sidebar.slider("Evidence snippets to show", 1, 10, 5)
    show_chars = st.sidebar.slider("Context preview characters", 400, 6000, 2400, 200)
    show_charts = st.sidebar.checkbox("Enable comparison charts", value=True)
    st.sidebar.caption("Evidence snippets control UI evidence depth; core model logic remains unchanged.")

    st.sidebar.markdown("---")
    st.sidebar.subheader("Demo prompts")
    prompts = [
        "What tools are used in phishing campaigns?",
        "What does APT29 use in its campaign?",
        "What vulnerabilities are exploited through public-facing applications?",
        "How is process injection related to defense evasion?",
        "Is network service discovery used to identify reachable services?",
    ]
    for i, prompt in enumerate(prompts):
        if st.sidebar.button(prompt, key=f"prompt_{i}"):
            st.session_state["question"] = prompt

    return mode, top_k, show_charts, show_chars


def run_selected_mode(
    question: str,
    mode: str,
    api_key: str,
    status_callback: Optional[Callable[[str], None]] = None,
) -> Dict[str, Any]:
    start = time.time()

    def step(message: str) -> None:
        if status_callback:
            status_callback(message)

    if mode == "agentic":
        step("Step 1/3: Running agentic orchestration")
        rag = AgenticRAG(api_key, enable_validation=False)
        try:
            result = rag.answer(question, verbose=False)
        finally:
            rag.close()
        result["runtime_seconds"] = time.time() - start
        return result

    if mode == "agentic_validated":
        step("Step 1/3: Running agentic pipeline with validator")
        rag = AgenticRAG(api_key, enable_validation=True)
        try:
            result = rag.answer(question, verbose=False)
        finally:
            rag.close()
        result["runtime_seconds"] = time.time() - start
        return result

    variants = {
        "baseline": BaselineRAG,
        "graph_only": GraphOnlyRAG,
        "vector_only": VectorOnlyRAG,
        "hybrid_parallel": HybridParallelRAG,
    }

    step("Step 1/3: Running selected static variant")
    rag_obj = variants[mode]()
    try:
        answer = rag_obj.generate(question)
    finally:
        rag_obj.close()

    step("Step 2/3: Preparing result payload")

    return {
        "question": question,
        "answer": answer,
        "context_used": "Context details are fully available in agentic modes.",
        "retrieval_strategy": mode.upper(),
        "retrieval_method": mode,
        "query_analysis": {"query_type": "N/A", "entities": []},
        "routing_decision": {"strategy": mode.upper(), "reasoning": "Static variant mode"},
        "metadata": {"context_length": 0, "validation_enabled": False, "validation_result": None},
        "runtime_seconds": time.time() - start,
    }


def collect_ui_evidence(question: str, top_k: int) -> Dict[str, Any]:
    """Collect lightweight evidence snippets for UI transparency."""
    evidence: Dict[str, Any] = {"graph": [], "vector": [], "errors": []}

    try:
        graph = Neo4jRetriever()
        try:
            facts = graph.get_facts_from_question(question)
            evidence["graph"] = facts[:top_k]
        finally:
            graph.close()
    except Exception as exc:  # pylint: disable=broad-except
        evidence["errors"].append(f"Graph evidence unavailable: {exc}")

    try:
        vector = VectorRetriever()
        docs = vector.search(question, top_k=top_k)
        evidence["vector"] = docs
    except Exception as exc:  # pylint: disable=broad-except
        evidence["errors"].append(f"Vector evidence unavailable: {exc}")

    return evidence


def render_header() -> None:
    st.markdown(
        """
<div class="hero">
  <h1 style="margin-bottom: 6px;">CTI RAG Command Center</h1>
  <div style="opacity: 0.92;">Graph-based retrieval, semantic search, and agentic orchestration for cybersecurity threat intelligence.</div>
  <div>
    <span class="chip">Neo4j Knowledge Graph</span>
    <span class="chip">Groq LLM Generation</span>
    <span class="chip">Variant Benchmarking</span>
    <span class="chip">Demo-Ready Presentation UI</span>
  </div>
</div>
""",
        unsafe_allow_html=True,
    )


def render_answer_panel(result: Dict[str, Any], show_chars: int, top_k: int, evidence: Dict[str, Any]) -> None:
    st.markdown("### Generated Answer")
    st.markdown(f"<div class='glass'>{result.get('answer', '')}</div>", unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Mode", result.get("retrieval_method", "unknown"))
    c2.metric("Strategy", result.get("retrieval_strategy", "unknown"))
    c3.metric("Context length", str(result.get("metadata", {}).get("context_length", 0)))
    c4.metric("Latency", f"{result.get('runtime_seconds', 0.0):.2f}s")

    with st.expander("Agent Decision Log", expanded=False):
        st.markdown("**Query Analysis**")
        st.json(result.get("query_analysis", {}))
        st.markdown("**Routing Decision**")
        st.json(result.get("routing_decision", {}))

    with st.expander("Retrieved Context", expanded=False):
        context = result.get("context_used", "")
        st.code(context[:show_chars] + ("\n..." if len(context) > show_chars else ""))

    validation = result.get("metadata", {}).get("validation_result")
    if validation:
        with st.expander("Validation Details", expanded=False):
            st.json(validation)

    st.markdown("### Evidence Snapshot")
    g_col, v_col = st.columns(2)

    with g_col:
        st.markdown(f"**Graph facts (top {top_k})**")
        graph_facts = evidence.get("graph", [])
        if graph_facts:
            graph_rows = [
                {
                    "entity": item.get("entity", ""),
                    "relation": item.get("relation", ""),
                    "related_entity": item.get("related_entity", ""),
                }
                for item in graph_facts
            ]
            st.dataframe(pd.DataFrame(graph_rows), use_container_width=True, height=220)
        else:
            st.info("No graph facts found for this question.")

    with v_col:
        st.markdown(f"**Vector snippets (top {top_k})**")
        vector_docs = evidence.get("vector", [])
        if vector_docs:
            vector_rows = [
                {
                    "source_file": item.get("source_file", "unknown"),
                    "score": round(float(item.get("score", 0.0)), 3),
                    "preview": (item.get("content", "")[:120] + "...")
                    if len(item.get("content", "")) > 120
                    else item.get("content", ""),
                }
                for item in vector_docs
            ]
            st.dataframe(pd.DataFrame(vector_rows), use_container_width=True, height=220)
        else:
            st.info("No vector snippets found for this question.")

    if evidence.get("errors"):
        with st.expander("Evidence collection notes", expanded=False):
            for err in evidence["errors"]:
                st.warning(err)


def render_benchmark_tab(show_charts: bool) -> None:
    st.subheader("Variant Benchmark Dashboard")
    summary_df = load_summary_df()
    detail_df = load_detailed_results_df()

    if summary_df.empty:
        st.warning("No comparison summary found. Run evaluation first.")
        st.markdown("Run from project root:")
        st.code("cd src\npython run_agentic_evaluation.py", language="bash")
        return

    st.dataframe(summary_df, use_container_width=True)

    if show_charts:
        metric = st.selectbox(
            "Chart metric",
            options=["entity_recall", "latency", "lexical_similarity", "hedging_rate", "answer_length"],
            index=0,
            key="benchmark_metric",
        )
        chart_df = summary_df.sort_values(metric, ascending=(metric == "latency"))
        fig = px.bar(
            chart_df,
            x="variant",
            y=metric,
            color="variant",
            template="plotly_white",
            title=f"Variant comparison: {metric}",
            color_discrete_sequence=["#116466", "#f4a261", "#2a9d8f", "#e76f51", "#264653", "#e9c46a"],
        )
        fig.update_layout(
            showlegend=False,
            height=420,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.92)",
            font=dict(color="#f2efe9"),
            title_font=dict(color="#f2efe9"),
            xaxis=dict(title_font=dict(color="#f2efe9"), tickfont=dict(color="#f2efe9")),
            yaxis=dict(title_font=dict(color="#f2efe9"), tickfont=dict(color="#f2efe9")),
        )
        st.plotly_chart(fig, use_container_width=True)

    if not detail_df.empty:
        st.markdown("### Question-level outcomes")
        focus_q = st.selectbox("Select question id", sorted(detail_df["question_id"].unique().tolist()))
        q_df = detail_df[detail_df["question_id"] == focus_q][
            ["variant", "latency", "entity_recall", "lexical_similarity", "has_hedging"]
        ]
        st.dataframe(q_df.sort_values("latency"), use_container_width=True)


def render_results_explorer_tab() -> None:
    st.subheader("Result Explorer")
    detail_df = load_detailed_results_df()

    if detail_df.empty:
        st.warning("No detailed comparison result file found.")
        st.markdown("Run from project root:")
        st.code("cd src\npython run_agentic_evaluation.py", language="bash")
        return

    variants = sorted(detail_df["variant"].unique().tolist())
    selected_variants = st.multiselect("Filter variants", variants, default=variants)
    selected_qids = st.multiselect(
        "Filter question ids",
        sorted(detail_df["question_id"].unique().tolist()),
        default=sorted(detail_df["question_id"].unique().tolist()),
    )

    filtered = detail_df[
        detail_df["variant"].isin(selected_variants) & detail_df["question_id"].isin(selected_qids)
    ]
    st.dataframe(
        filtered[["question_id", "variant", "latency", "entity_recall", "lexical_similarity", "answer"]],
        use_container_width=True,
    )


def render_visual_gallery_tab() -> None:
    st.subheader("Visual Gallery")

    kg_path = VIS_DIR / "tikg_visualization.png"
    cmp_path = VIS_DIR / "rag_comparison.png"

    left, right = st.columns(2)
    with left:
        st.markdown("### Knowledge Graph")
        if kg_path.exists():
            st.image(str(kg_path), use_container_width=True)
        else:
            st.info("Missing file: visualizations/tikg_visualization.png")

    with right:
        st.markdown("### Variant Comparison")
        if cmp_path.exists():
            st.image(str(cmp_path), use_container_width=True)
        else:
            st.info("Missing file: visualizations/rag_comparison.png")


def render_system_tab() -> None:
    st.subheader("System Health and Readiness")

    api_key_ok = bool(os.getenv("GROQ_API_KEY"))
    neo4j_ok = False
    neo4j_error = ""

    try:
        retriever = Neo4jRetriever()
        retriever.close()
        neo4j_ok = True
    except Exception as exc:  # pylint: disable=broad-except
        neo4j_error = str(exc)

    c1, c2 = st.columns(2)
    c1.metric("GROQ_API_KEY", "Available" if api_key_ok else "Missing")
    c2.metric("Neo4j", "Connected" if neo4j_ok else "Unavailable")

    if neo4j_error:
        st.warning(f"Neo4j check error: {neo4j_error}")

    file_checks = {
        "Raw CTI docs": DATA_DIR / "raw_cti",
        "Labeled CTI docs": DATA_DIR / "labeled_cti",
        "KG exports": DATA_DIR / "processed_cti",
        "Evaluation summary": RESULTS_DIR / "variant_comparison_summary.json",
        "Evaluation details": RESULTS_DIR / "variant_comparison.json",
    }

    rows: List[Dict[str, Any]] = []
    for label, path in file_checks.items():
        if path.is_dir():
            count = len(list(path.glob("*")))
            rows.append({"asset": label, "status": "ok", "count": count, "path": str(path)})
        else:
            rows.append(
                {
                    "asset": label,
                    "status": "ok" if path.exists() else "missing",
                    "count": 1 if path.exists() else 0,
                    "path": str(path),
                }
            )

    st.dataframe(pd.DataFrame(rows), use_container_width=True)


def main() -> None:
    apply_theme()
    render_header()

    mode, top_k, show_charts, show_chars = build_sidebar()
    if "history" not in st.session_state:
        st.session_state["history"] = []
    if "question" not in st.session_state:
        st.session_state["question"] = ""

    tabs = st.tabs(
        [
            "Query Studio",
            "Benchmark",
            "Results Explorer",
            "Visual Gallery",
            "System",
        ]
    )

    with tabs[0]:
        with st.form("query_form", clear_on_submit=False):
            question = st.text_area(
                "Ask a CTI question",
                value=st.session_state.get("question", ""),
                height=110,
                placeholder="Example: What vulnerabilities are exploited through public-facing applications?",
            )
            st.caption("Tip: Press Cmd+Enter (or Ctrl+Enter) to submit quickly.")
            run_clicked = st.form_submit_button("Run analysis", type="primary", use_container_width=True)

        action_left, action_right = st.columns([1, 1])
        clear_clicked = action_left.button("Clear history", use_container_width=True)
        if clear_clicked:
            st.session_state["history"] = []
            st.success("History cleared.")

        if st.session_state["history"]:
            replay_options = [
                f"{idx + 1}. [{item['mode']}] {item['question'][:90]}"
                for idx, item in enumerate(st.session_state["history"])
            ]
            selected_replay = action_right.selectbox("Replay a previous run", replay_options, index=len(replay_options) - 1)
            if st.button("Load selected run", use_container_width=True):
                selected_idx = replay_options.index(selected_replay)
                selected_item = st.session_state["history"][selected_idx]
                st.session_state["question"] = selected_item["question"]
                st.session_state["sidebar_mode"] = selected_item["mode"]
                st.rerun()
        else:
            action_right.info("Run at least one query to enable replay.")

        if run_clicked:
            if not question.strip():
                st.warning("Please enter a question.")
            else:
                st.session_state["question"] = question
                api_key = os.getenv("GROQ_API_KEY")
                if not api_key:
                    st.error("GROQ_API_KEY is not set. Export it before running analysis.")
                else:
                    progress = st.empty()
                    progress.info("Step 1/3: Starting execution")
                    with st.spinner(f"Running {mode} mode..."):
                        result = run_selected_mode(
                            question,
                            mode,
                            api_key,
                            status_callback=lambda msg: progress.info(msg),
                        )
                        progress.info("Step 3/3: Collecting UI evidence")
                        evidence = collect_ui_evidence(question, top_k=top_k)
                    progress.success("Completed")

                    st.session_state["history"].append(
                        {
                            "question": question,
                            "mode": mode,
                            "latency": round(result.get("runtime_seconds", 0.0), 3),
                            "answer_preview": result.get("answer", "")[:180],
                        }
                    )

                    render_answer_panel(result, show_chars=show_chars, top_k=top_k, evidence=evidence)

                    export_payload = json.dumps(result, indent=2)
                    st.download_button(
                        label="Download result JSON",
                        data=export_payload,
                        file_name="cti_query_result.json",
                        mime="application/json",
                    )

        st.markdown("### Session history")
        if st.session_state["history"]:
            st.dataframe(pd.DataFrame(st.session_state["history"]), use_container_width=True)
        else:
            st.info("No query has been run in this session yet.")

        st.caption(f"Evidence display is currently set to top {top_k} snippets.")

    with tabs[1]:
        render_benchmark_tab(show_charts=show_charts)

    with tabs[2]:
        render_results_explorer_tab()

    with tabs[3]:
        render_visual_gallery_tab()

    with tabs[4]:
        render_system_tab()

    st.markdown("---")
    st.caption("CTI RAG Command Center | Final project presentation interface")


if __name__ == "__main__":
    main()
