Here is the final, perfectly formatted README with your **actual screenshots placed in their exact correct logical sections** (Traffic Generation, Detection Engine, and Power BI Dashboard).

Copy this entire block and paste it into your GitHub `README.md` file.

***

```markdown
# AI Security Monitoring & Detection Lab (AI SecOps)

## 📌 Executive Summary
Deploying AI models without telemetry is a critical vulnerability. Standard application logs do not capture the nuances of LLM exploitation. This project demonstrates **AI Security Operations (AI SecOps)** by building an end-to-end detection and monitoring pipeline. 

I simulated a brute-force Prompt Injection attack (OWASP LLM01) against an LLM endpoint, ingested the logs into a structured SQLite database, engineered SQL-based detection rules, mapped the findings to **MITRE ATLAS**, and built an executive **Power BI SOC Dashboard** to visualize the threat landscape.

## 🏗️ System Architecture

```mermaid
graph LR
    A[FastAPI RAG Endpoint] -->|JSON Logs| B(api_access.log)
    B -->|Python Ingestion| C[(SQLite DB)]
    C -->|Detection Queries| D{Detection Engine}
    D -->|MITRE ATLAS Mapping| E[Threat Intel]
    C -->|Live Connection| F[Power BI SOC Dashboard]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#bbf,stroke:#333,stroke-width:2px
    style F fill:#bfb,stroke:#333,stroke-width:2px
```

**The Pipeline Components:**
1.  **Traffic Generation:** A Python script simulating both benign traffic and OWASP LLM01 Prompt Injection attacks.
2.  **Log Ingestion:** A Python script that parses unstructured text logs into a structured SQLite database.
3.  **Detection Engineering:** SQL queries that identify anomalies (e.g., brute-force attempts from a single IP).
4.  **Threat Intel Mapping:** Automatically mapping detected attacks to the **MITRE ATLAS** framework (`AML.T0051`).
5.  **Visualization:** A Power BI executive dashboard for real-time monitoring.

## 🧪 Evidence & Telemetry

### 1. Traffic Generation (The Attack)
*Simulating 20 requests, including malicious Prompt Injections and benign traffic against a FastAPI endpoint.*
<img width="1366" height="718" alt="Traffic Generation" src="https://github.com/user-attachments/assets/8841ca4e-d6c2-46e1-9014-42b6347b2fd6" />

### 2. Detection Engine (The Brain)
*The Python script ingests logs into SQLite, runs detection rules, and maps the attacks to MITRE ATLAS (`AML.T0051`).*
<img width="1366" height="721" alt="Detection Engine" src="https://github.com/user-attachments/assets/cc3eb321-bfdc-45a0-9141-92d17cce77e8" />

### 3. Executive SOC Dashboard (Power BI)
*Real-time dashboard showing Total Requests (20), Blocked Attacks (11), Attack Rate (55%), and a breakdown of Top Attacker IPs and Threat Types.*
<img width="1366" height="703" alt="Power BI SOC Dashboard" src="https://github.com/user-attachments/assets/e6ec67d2-65a8-445f-b992-bfff68f9ca68" />

## 💻 Technical Stack
- **Log Generation & Parsing:** Python 3.12, `requests`, `sqlite3`
- **Detection Engine:** SQL (Structured Query Language)
- **Threat Intelligence:** MITRE ATLAS Framework
- **Business Intelligence:** Power BI (DAX, Data Modeling)
- **Target Application:** FastAPI (Project 2: Secure RAG)

## 🚀 How to Run
1. **Install Dependencies:**
   ```bash
   pip install requests pandas
   ```
2. **Generate Traffic (Simulate Attacks):**
   ```bash
   python generate_traffic.py
   ```
3. **Run Detection Engine & Ingest to SQLite:**
   ```bash
   python detect_threats.py
   ```
4. **Visualize:**
   - Open **Power BI Desktop**.
   - Connect to `security_monitoring.db` using the Python script connector.
   - Load the `security_logs` table.

## 🎯 Senior-Level Skills Demonstrated
- **AI SecOps:** Building a SIEM-like ingestion pipeline for AI logs.
- **Detection Engineering:** Writing SQL-based rules to identify OWASP LLM01 attacks.
- **Threat Modeling:** Mapping real-world logs to MITRE ATLAS (`AML.T0051`).
- **DAX & Power BI:** Creating custom measures (`Attack Rate`, `Blocked Attacks`) to calculate real-time security metrics.
- **Executive Communication:** Designing dashboards to communicate risk to CISOs and stakeholders.

---
*Conducted by Salphine Chemos as part of an AI Security Engineering portfolio.*
```
