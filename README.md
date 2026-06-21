# Weekly Product Review Pulse

An autonomous AI agent pipeline that scrapes, analyzes, clusters, and reports on Google Play Store reviews, delivering formatted insights via a custom Google Workspace MCP Server.

## Project Architecture
The system is divided into four cleanly decoupled layers:
1. **Ingestion Layer:** Connects to the Google Play Store to fetch raw review data.
2. **Reasoning Layer:** Scrubs PII, generates vector embeddings (BGE), clusters reviews (UMAP + HDBSCAN), and synthesizes themes using a Groq LLM API.
3. **Delivery Layer:** Formats the outputs (Markdown/HTML) and sends them to a dedicated remote MCP Server.
4. **Orchestration Layer:** A unified CLI (`main.py`) that manages the pipeline execution and ensures idempotency.

---

## Installation & Setup

1. **Virtual Environment:**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Environment Variables:**
   Create a `.env` file in the root of the project with the following keys:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   TEST_DOC_ID=your_google_doc_id
   TEST_TO_EMAIL=stakeholder@yourcompany.com
   ```
   *(Note: The MCP Server Service Account must have Editor permissions to your `TEST_DOC_ID`.)*

---

## Usage

You can run the full end-to-end pipeline using the main orchestration script:

```bash
# Run with default settings (Groww app, 8-week lookback)
python src/main.py

# Run for a specific app ID and custom timeframe
python src/main.py --app_id com.whatsapp --weeks 12
```

---

## Automated Scheduling (Cron)

This agent is designed to run completely autonomously. You can schedule it to run every Monday morning at 8:00 AM using `cron` (if on Linux/Mac) or Task Scheduler (if on Windows).

**Example Crontab (Linux/Mac):**
```bash
0 8 * * 1 cd /path/to/project && /path/to/project/venv/bin/python src/main.py >> logs/cron.log 2>&1
```

**Idempotency Guarantee:**
If the script is accidentally executed multiple times in the same week, the internal `audit_log.json` will safely intercept the execution, preventing any duplicate emails or appended Google Doc entries.
