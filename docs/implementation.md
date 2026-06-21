# Phase-Wise Implementation Plan: Weekly Product Review Pulse

This document outlines the step-by-step, phase-wise implementation plan for the **Weekly Product Review Pulse** system, based on the architecture, problem statement, and custom MCP server requirements.

## Overview
The system will be built iteratively in Python. It is broken down into four key phases to ensure modularity, early testing, and smooth integration with the external MCP Server (`mcp-server-production-e3f0.up.railway.app`).

---

## Phase 1: Project Setup & Ingestion Layer
**Goal:** Establish the project foundation and successfully retrieve raw review data from the Google Play Store.

1. **Repository Initialization**
   - Setup a Python virtual environment (`venv` or `poetry`).
   - Create the basic directory structure (`src/`, `tests/`, `data/`).
   - Define initial dependencies (`google-play-scraper`, `requests`, `python-dotenv`).

2. **Ingestion Module (`src/ingestion/`)**
   - Implement a scraper utilizing `google-play-scraper`.
   - Add filtering logic to fetch only reviews from the past 8–12 weeks.
   - Implement pagination and rate limiting safeguards.
   - **Deliverable:** A script that outputs a CSV or JSON file containing raw review data (text, rating, date) for the Groww app.

---

## Phase 2: Data Processing & Reasoning Layer
**Goal:** Sanitize the raw data, group it logically, and use an LLM to generate insights.

1. **PII Scrubbing**
   - Implement a Regex-based sanitization step to strip emails, phone numbers, and IDs from review texts before they leave the local environment.

2. **Embedding & Clustering (`src/reasoning/clustering.py`)**
   - Add dependencies (`sentence-transformers`, `umap-learn`, `hdbscan`, `pandas`).
   - Convert review text into vector embeddings using a free BGE model (e.g., `BAAI/bge-small-en-v1.5`).
   - Apply UMAP for dimensionality reduction.
   - Apply HDBSCAN to group similar reviews into thematic clusters.

3. **LLM Synthesis (`src/reasoning/llm.py`)**
   - Integrate the Groq LLM API for high-speed synthesis.
   - Create a prompt pipeline that takes clustered reviews and outputs:
     - Theme Names
     - Verbatim Quotes
     - Actionable Ideas
   - **Quote Validation Step:** Implement strict substring matching to ensure LLM-generated quotes exactly match the original raw reviews.
   - **Deliverable:** A JSON object representing the final parsed insights (themes, quotes, actions).

---

## Phase 3: Formatting & Delivery Layer (MCP Integration)
**Goal:** Format the insights correctly and deliver them via the dedicated MCP servers.

1. **Output Formatting (`src/formatting/`)**
   - Create a Markdown generator to format the Google Doc payload.
   - Create an HTML generator to format the email teaser.

2. **MCP Delivery API Client (`src/delivery/`)**
   - Implement a REST client to call the external MCP server.
   - Integrate `POST /append_to_doc` (`{"doc_id": "...", "content": "markdown_string"}`).
   - Integrate `POST /create_email_draft` (`{"to": "...", "subject": "...", "body": "html_string"}`).

3. **Idempotency Strategy**
   - Implement a lightweight local state store (`audit_log.json` or SQLite).
   - Ensure the system checks this log before calling the delivery API to prevent duplicate reports for the same week.
   - **Deliverable:** The system successfully appends to a Google Doc and creates a Gmail draft without duplication on consecutive runs.

---

## Phase 4: Orchestration, Testing & Deployment
**Goal:** Tie all modules together into a reliable, scheduleable application.

1. **CLI & Orchestration (`src/main.py`)**
   - Use `argparse` or `click` to create a CLI interface.
   - Command example: `python src/main.py run --product=groww --week=2026-W22`.
   - Wire the ingestion, reasoning, formatting, and delivery layers together in the main execution flow.

2. **Testing**
   - Write unit tests for the PII scrubber and the Quote Validator.
   - Mock the LLM and MCP Delivery endpoints to test the pipeline end-to-end without network calls.

3. **Deployment Readiness**
   - Finalize `requirements.txt`.
   - Setup a sample cron job script or GitHub Action for weekly execution.
   - **Deliverable:** A fully automated system that can be deployed on a server or run locally via a single command.
