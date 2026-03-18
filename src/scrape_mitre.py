import requests
from bs4 import BeautifulSoup
import os
import re

BASE_URL = "https://attack.mitre.org"
OUTPUT_DIR = "../data/raw_cti"
REQUEST_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; CTI-RAG-DataCollector/1.0)"
}

TECHNIQUE_URLS = [
    # Initial Access
    "https://attack.mitre.org/techniques/T1190/",  # Exploit Public-Facing Application
    "https://attack.mitre.org/techniques/T1133/",  # External Remote Services
    "https://attack.mitre.org/techniques/T1566/",  # Phishing
    "https://attack.mitre.org/techniques/T1195/",  # Supply Chain Compromise
    "https://attack.mitre.org/techniques/T1091/",  # Replication Through Removable Media

    # Execution
    "https://attack.mitre.org/techniques/T1059/",  # Command and Scripting Interpreter
    "https://attack.mitre.org/techniques/T1203/",  # Exploitation for Client Execution
    "https://attack.mitre.org/techniques/T1204/",  # User Execution
    "https://attack.mitre.org/techniques/T1047/",  # Windows Management Instrumentation
    "https://attack.mitre.org/techniques/T1053/",  # Scheduled Task/Job
    "https://attack.mitre.org/techniques/T1106/",  # Native API
    "https://attack.mitre.org/techniques/T1129/",  # Shared Modules
    "https://attack.mitre.org/techniques/T1648/",  # Serverless Execution

    # Persistence
    "https://attack.mitre.org/techniques/T1098/",  # Account Manipulation
    "https://attack.mitre.org/techniques/T1136/",  # Create Account
    "https://attack.mitre.org/techniques/T1543/",  # Create or Modify System Process
    "https://attack.mitre.org/techniques/T1574/",  # Hijack Execution Flow
    "https://attack.mitre.org/techniques/T1037/",  # Boot or Logon Initialization Scripts

    # Privilege Escalation
    "https://attack.mitre.org/techniques/T1068/",  # Exploitation for Privilege Escalation
    "https://attack.mitre.org/techniques/T1055/",  # Process Injection
    "https://attack.mitre.org/techniques/T1134/",  # Access Token Manipulation
    "https://attack.mitre.org/techniques/T1484/",  # Domain Policy Modification
    "https://attack.mitre.org/techniques/T1611/",  # Escape to Host

    # Defense Evasion
    "https://attack.mitre.org/techniques/T1027/",  # Obfuscated Files or Information
    "https://attack.mitre.org/techniques/T1070/",  # Indicator Removal
    "https://attack.mitre.org/techniques/T1140/",  # Deobfuscate/Decode Files or Information
    "https://attack.mitre.org/techniques/T1222/",  # File and Directory Permissions Modification
    "https://attack.mitre.org/techniques/T1564/",  # Hide Artifacts
    "https://attack.mitre.org/techniques/T1112/",  # Modify Registry
    "https://attack.mitre.org/techniques/T1218/",  # System Binary Proxy Execution
    "https://attack.mitre.org/techniques/T1620/",  # Reflective Code Loading

    # Credential Access
    "https://attack.mitre.org/techniques/T1110/",  # Brute Force
    "https://attack.mitre.org/techniques/T1555/",  # Credentials from Password Stores
    "https://attack.mitre.org/techniques/T1003/",  # OS Credential Dumping
    "https://attack.mitre.org/techniques/T1528/",  # Steal Application Access Token
    "https://attack.mitre.org/techniques/T1552/",  # Unsecured Credentials

    # Discovery
    "https://attack.mitre.org/techniques/T1087/",  # Account Discovery
    "https://attack.mitre.org/techniques/T1010/",  # Application Window Discovery
    "https://attack.mitre.org/techniques/T1083/",  # File and Directory Discovery
    "https://attack.mitre.org/techniques/T1046/",  # Network Service Discovery
    "https://attack.mitre.org/techniques/T1033/",  # System Owner/User Discovery
    "https://attack.mitre.org/techniques/T1082/",  # System Information Discovery
    "https://attack.mitre.org/techniques/T1016/",  # System Network Configuration Discovery

    # Lateral Movement
    "https://attack.mitre.org/techniques/T1021/",  # Remote Services
    "https://attack.mitre.org/techniques/T1550/",  # Use Alternate Authentication Material
    "https://attack.mitre.org/techniques/T1210/",  # Exploitation of Remote Services

    # Command and Control
    "https://attack.mitre.org/techniques/T1071/",  # Application Layer Protocol
    "https://attack.mitre.org/techniques/T1105/",  # Ingress Tool Transfer
    "https://attack.mitre.org/techniques/T1573/",  # Encrypted Channel
    "https://attack.mitre.org/techniques/T1095/",  # Non-Application Layer Protocol
    "https://attack.mitre.org/techniques/T1102/",  # Web Service

    # Exfiltration
    "https://attack.mitre.org/techniques/T1041/",  # Exfiltration Over C2 Channel
    "https://attack.mitre.org/techniques/T1567/",  # Exfiltration Over Web Service
    "https://attack.mitre.org/techniques/T1020/",  # Automated Exfiltration

    # Impact
    "https://attack.mitre.org/techniques/T1486/",  # Data Encrypted for Impact
    "https://attack.mitre.org/techniques/T1491/",  # Defacement
    "https://attack.mitre.org/techniques/T1489/"   # Service Stop
]

os.makedirs(OUTPUT_DIR, exist_ok=True)

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def scrape_technique(url):
    response = requests.get(url, headers=REQUEST_HEADERS, timeout=20)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "lxml")

    title_node = soup.find("h1")
    if not title_node:
        print(f"Skipping {url}, no title found")
        return
    title = title_node.get_text(strip=True)

    content_div = soup.find("div", class_="description-body")
    if not content_div:
        print(f"Skipping {url}, no content found")
        return

    paragraphs = content_div.find_all("p")
    text_content = " ".join(p.get_text() for p in paragraphs)
    text_content = clean_text(text_content)

    filename = title.lower().replace(" ", "_").replace("/", "") + ".txt"
    filepath = os.path.join(OUTPUT_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(title + "\n\n")
        f.write(text_content)

    print(f"[✔] Saved: {filename}")

if __name__ == "__main__":
    success = 0
    failed = 0

    for url in TECHNIQUE_URLS:
        try:
            scrape_technique(url)
            success += 1
        except Exception as exc:
            failed += 1
            print(f"[✖] Failed: {url} ({exc})")

    print(f"\nDone. Success: {success}, Failed: {failed}, Total: {len(TECHNIQUE_URLS)}")
