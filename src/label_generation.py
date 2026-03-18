import os
import json
import re
from pathlib import Path
from groq import Groq # type: ignore

# ===== PATHS =====
RAW_CTI_DIR = Path("../data/raw_cti")
LABELED_CTI_DIR = Path("../data/labeled_cti")
LABELED_CTI_DIR.mkdir(exist_ok=True)

# ===== GROQ CLIENT =====
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ===== FEW-SHOT PROMPT =====
FEW_SHOT_PROMPT = """
You are a cybersecurity threat intelligence analyst.

Your task is to extract structured threat intelligence from the given text.

Use ONLY the following entity types:
- THREAT_ACTOR
- MALWARE
- TOOL
- VULNERABILITY
- TTP
- TARGET

Use ONLY the following relation types with these rules:
- USES: when an actor, malware, or technique uses a tool, vulnerability, or method
- EXPLOITS: when a vulnerability is explicitly exploited
- TARGETS: when an attack targets a system, host, service, or infrastructure
- DELIVERS: ONLY when malware or a tool delivers another payload or component
- ATTRIBUTED_TO: when an attack or technique is linked to an actor

DO NOT create relations to:
- security frameworks (e.g., OWASP Top 10, CWE Top 25)
- reference documents or standards

Output must strictly follow this JSON format:

{
  "text_id": "<file_name>",
  "entities": [
    {
      "id": "E1",
      "text": "<exact phrase from text>",
      "type": "<ENTITY_TYPE>"
    }
  ],
  "relations": [
    {
      "source_id": "E1",
      "relation": "<RELATION_TYPE>",
      "target_id": "E2"
    }
  ]
}

--- EXAMPLE ---

Text:
APT29 exploited public-facing web applications to gain access to government servers.

Output:
{
  "text_id": "example.txt",
  "entities": [
    {"id": "E1", "text": "APT29", "type": "THREAT_ACTOR"},
    {"id": "E2", "text": "public-facing web applications", "type": "TARGET"},
    {"id": "E3", "text": "Exploit Public-Facing Application", "type": "TTP"}
  ],
  "relations": [
    {"source_id": "E1", "relation": "USES", "target_id": "E3"},
    {"source_id": "E3", "relation": "TARGETS", "target_id": "E2"}
  ]
}

--- END OF EXAMPLE ---
"""

def load_cti_file(filename):
    return (RAW_CTI_DIR / filename).read_text(encoding="utf-8")

def build_prompt(text, filename):
    return f"""
{FEW_SHOT_PROMPT}

--- INPUT TEXT ---
File name: {filename}

{text}

--- OUTPUT ---
"""


def extract_json_payload(text):
  """Extract JSON content from model output, including fenced blocks."""
  if not text:
    return ""

  cleaned = text.strip()

  fenced = re.search(r"```(?:json)?\s*(\{[\s\S]*\})\s*```", cleaned)
  if fenced:
    return fenced.group(1).strip()

  start = cleaned.find("{")
  end = cleaned.rfind("}")
  if start != -1 and end != -1 and end > start:
    return cleaned[start:end + 1].strip()

  return cleaned


def generate_structured_label(prompt, max_retries=3):
  """Call LLM and return validated JSON string."""
  for attempt in range(1, max_retries + 1):
    response = client.chat.completions.create(
      model="llama-3.1-8b-instant",
      messages=[
        {"role": "system", "content": "You are a cybersecurity expert. Respond with strict JSON only."},
        {"role": "user", "content": prompt}
      ],
      temperature=0
    )

    output_text = response.choices[0].message.content or ""
    payload = extract_json_payload(output_text)

    try:
      parsed = json.loads(payload)
      return json.dumps(parsed, ensure_ascii=False, indent=2)
    except json.JSONDecodeError as exc:
      print(f"  [retry {attempt}/{max_retries}] invalid JSON: {exc}")

  raise ValueError("Model output was not valid JSON after retries")

if __name__ == "__main__":
    for cti_file in RAW_CTI_DIR.glob("*.txt"):
        print(f"Processing: {cti_file.name}")

        cti_text = cti_file.read_text(encoding="utf-8")
        prompt = build_prompt(cti_text, cti_file.name)

    output_path = LABELED_CTI_DIR / f"{cti_file.stem}_labeled.json"

    try:
      output_json = generate_structured_label(prompt)
      with open(output_path, "w", encoding="utf-8") as f:
        f.write(output_json)
      print(f"[✔] Saved: {output_path}")
    except Exception as exc:
      print(f"[✖] Failed: {cti_file.name} ({exc})")