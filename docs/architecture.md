# Detailed System Architecture: Weekly Product Review Pulse

## 1. Introduction
The **Weekly Product Review Pulse** is an automated workflow designed to fetch, synthesize, and disseminate user feedback from the Google Play Store specifically for the **Groww** platform. The overarching goal is to provide concise, actionable insights to product, support, and leadership teams without manual intervention.

To ensure strict security and proper modularity, all external state mutations (writing to Google Docs and sending emails via Gmail) are handled exclusively via the **Model Context Protocol (MCP)** through custom-built MCP servers included in this project. The agent executing the pulse acts purely as an orchestrator and data processor.

---

## 2. High-Level System Context

```mermaid
graph TD
    %% External Entities
    PlayStore[Google Play Store]
    Stakeholders[Groww Stakeholders]
    
    %% Core System
    subgraph "Weekly Review Pulse Agent"
        Scheduler[Scheduler/CLI]
        Ingestion[Ingestion Module]
        Reasoning[Reasoning & LLM Module]
        Formatter[Output Formatter]
    end
    
    %% MCP Infrastructure
    subgraph "Custom MCP Servers"
        DocsMCP[Google Docs MCP Server]
        GmailMCP[Gmail MCP Server]
    end
    
    %% Google Services
    GoogleDocs[Google Docs]
    Gmail[Gmail API]

    %% Data Flow
    Scheduler -->|Triggers Weekly| Ingestion
    PlayStore -->|Public Reviews| Ingestion
    Ingestion -->|Raw Scraped Data| Reasoning
    Reasoning -->|Thematic Insights, Quotes| Formatter
    Formatter -->|Structured Payloads| DocsMCP
    Formatter -->|HTML Teaser| GmailMCP
    
    DocsMCP -->|Append Section| GoogleDocs
    GmailMCP -->|Send Email with Doc Link| Gmail
    
    GoogleDocs -.->|Read/Review| Stakeholders
    Gmail -.->|Notification| Stakeholders
```

---

## 3. Core Components

The architecture is strictly decoupled into four primary layers to ensure maintainability and separation of concerns.

### 3.1. Data Retrieval Layer (Ingestion)
- **Responsibility:** Connect to the Google Play Store and retrieve public user reviews.
- **Mechanism:** A web scraper or unofficial API client tailored for the Play Store.
- **Constraints:**
  - Configurable rolling window (e.g., last 8–12 weeks).
  - Fetches paginated review data, handling rate limits securely.
  - Stores data ephemerally in memory or temporary local state for processing.

### 3.2. Reasoning Layer (Analysis & Summarization)
- **Responsibility:** Make sense of unstructured review data.
- **Mechanism:**
  - **PII Scrubbing:** An initial pass to redact emails, phone numbers, or account IDs from the raw text before sending data to an LLM.
  - **Embeddings & Clustering:** Uses a free BGE (BAAI General Embedding) model to convert review texts into vectors, followed by dimensionality reduction (UMAP) and density-based clustering (HDBSCAN) to group reviews logically.
  - **LLM Synthesis:** Utilizes a Groq LLM model for fast inference.
    - Identifies and names the recurring themes from the clusters (e.g., "App performance & bugs").
    - Extracts *verbatim* quotes. The system performs post-generation validation to strictly ensure the quote string is a substring of the raw review data.
    - Proposes high-level action ideas for product and support teams.

### 3.3. Output Generation Layer (Formatter)
- **Responsibility:** Translate LLM outputs into specific, rigid structures required by the downstream MCP tools.
- **Mechanism:**
  - Constructs the Google Docs batch update requests (Markdown-to-Docs or structured object mapping).
  - Generates the HTML/Plain Text payload for the Gmail teaser, incorporating the heading anchor link from the Google Doc.

### 3.4. Human-Visible Delivery Layer (Custom MCP Servers)
- **Responsibility:** Handle all authentication and interaction with Google Workspace APIs.
- **Mechanism:**
  - The core agent does **not** have Google credentials.
  - The agent calls tools exposed by the newly created **Docs MCP Server** and **Gmail MCP Server**.
  - **Docs MCP Tool (e.g., `append_pulse_report`):** Takes structured data, authenticates via its own secure environment, appends to the canonical "Groww Review Pulse" document, and returns the Heading ID/URL.
  - **Gmail MCP Tool (e.g., `send_pulse_notification`):** Takes the email content and the Docs URL, creates a draft, and optionally sends it directly to stakeholders.

---

## 4. Operational Mechanics

### 4.1. Execution Triggers
- **Scheduled Cron Job:** Designed to run every Monday morning (IST) autonomously.
- **CLI Trigger:** Allows manual execution and backfilling (e.g., `pulse run --product=groww --week=2026-W22`).

### 4.2. Idempotency Strategy
Idempotency is critical so that accidental double-runs do not spam stakeholders or duplicate the Google Doc.
- **Docs Anchoring:** The Docs MCP server searches for a specific header pattern (e.g., `## Pulse Report: 2026-W22`). If it exists, it aborts or overwrites the section rather than duplicating it.
- **Email Deduplication:** The Gmail MCP server checks sent mail for a subject line matching the week ID, preventing a second send.

### 4.3. Auditing and Traceability
- A lightweight local manifest or log file tracks the outcome of each run:
  ```json
  {
    "run_id": "groww_2026_w22",
    "timestamp": "2026-06-01T08:00:00Z",
    "reviews_ingested": 1450,
    "doc_heading_id": "h.12345abcde",
    "gmail_message_id": "msg_98765xyz"
  }
  ```

---

## 5. End-to-End Run Flow

```mermaid
sequenceDiagram
    autonumber
    actor Cron as Cron/CLI
    participant Agent as Pulse Agent
    participant PlayStore as Google Play
    participant LLM as Reasoning (LLM)
    participant DocsMCP as Docs MCP Server
    participant GmailMCP as Gmail MCP Server

    Cron->>Agent: Trigger Pulse Run (Groww, Week X)
    Agent->>PlayStore: Scrape reviews (last 8-12 weeks)
    PlayStore-->>Agent: Raw review data
    Agent->>Agent: Scrub PII from raw data
    Agent->>LLM: Pass data for clustering & synthesis
    LLM-->>Agent: Thematic insights, verbatim quotes, action ideas
    Agent->>Agent: Validate quotes & format outputs (Markdown + HTML)
    
    Agent->>DocsMCP: call append_pulse_report(content)
    DocsMCP->>DocsMCP: Check Idempotency (Does Week X exist?)
    DocsMCP-->>Agent: Returns Document URL & Heading ID
    
    Agent->>GmailMCP: call send_pulse_notification(HTML, Docs URL)
    GmailMCP->>GmailMCP: Check Idempotency (Did we send Week X?)
    GmailMCP-->>Agent: Returns Message ID
    
    Agent->>Agent: Log run to local manifest
    Agent-->>Cron: Run Completed Successfully
```

1. **Initialization:** The system is invoked by the scheduler or CLI with the target product (Groww) and the timeframe (e.g., ISO week).
2. **Ingestion:** The agent scrapes the Google Play Store for recent reviews.
3. **Preprocessing:** The raw review data undergoes PII scrubbing to ensure privacy and security.
4. **Analysis:** The sanitized data is clustered. The LLM processes these clusters to extract core themes, validate exact quotes, and generate actionable insights.
5. **Formatting:** The agent formats the insights into Google Docs-compatible Markdown and an HTML email teaser.
6. **Documentation (via MCP):** The agent instructs the Docs MCP server to append the report. The server handles authentication, performs idempotency checks, and returns a direct link to the newly created section.
7. **Notification (via MCP):** The agent instructs the Gmail MCP server to send an email. The server drafts (or sends) the email containing the deep link to the Google Doc, and returns a tracking ID.
8. **Finalization:** The run is recorded in the local audit log.

---

## 6. Security & Credentials
- **No Secrets in Agent Code:** The core agent orchestration logic contains zero OAuth tokens.
- **MCP Server Configurations:** The Google API credentials (Client ID, Secret, Refresh Tokens) live exclusively within the configuration files of the custom Docs and Gmail MCP servers.
- **Human-in-the-Loop (Optional Staging):** For the initial rollout, the Gmail MCP server can be configured to only create *Drafts* instead of sending, allowing human review before final dispatch.
