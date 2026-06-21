import json
import os
from dotenv import load_dotenv

from formatting.formatters import generate_markdown_report, generate_email_text
from delivery.mcp_client import append_to_doc, create_email_draft
from delivery.audit import has_run, record_run

load_dotenv()

def run_phase3(insights_file: str, product: str, week_id: str):
    print(f"--- Starting Phase 3 (Delivery) ---")
    
    # 1. Idempotency Check
    if has_run(product, week_id):
        print(f"Run for {product} {week_id} has already been executed. Skipping to prevent duplicates.")
        return
        
    # 2. Load Insights
    print(f"Loading insights from {insights_file}...")
    if not os.path.exists(insights_file):
        print("Insights file not found. Please run Phase 2 first.")
        return
        
    with open(insights_file, 'r', encoding='utf-8') as f:
        insights = json.load(f)
        
    # 3. Formatting
    print("Formatting report...")
    md_content = generate_markdown_report(product, week_id, insights)
    
    # In a real scenario, this would be the URL returned by the Docs MCP
    doc_url_placeholder = f"https://docs.google.com/document/d/TEST_DOC_ID/heading=h.TEST"
    email_content = generate_email_text(product, week_id, insights, doc_url_placeholder)
    
    # 4. Delivery via MCP
    target_doc_id = os.environ.get("TEST_DOC_ID", "dummy_doc_id_123")
    target_email = os.environ.get("TEST_TO_EMAIL", "stakeholders@groww.test")
    
    print("Sending to Docs MCP...")
    doc_res = append_to_doc(target_doc_id, md_content)
    
    if doc_res is None:
        print("Failed to append to doc. Halting pipeline.")
        print("NOTE: This usually happens if the TEST_DOC_ID is invalid or the MCP server lacks permissions.")
        return
        
    print("Sending to Gmail MCP...")
    email_res = create_email_draft(target_email, f"Pulse Report - {week_id}", email_content)
    
    if email_res is None:
        print("Failed to create email draft.")
        # We might still record the run or handle partial failure
        
    # 5. Record Run (Idempotency)
    print("Recording run in audit log...")
    record_run(product, week_id, doc_res, email_res)
    print("Phase 3 complete!")

if __name__ == "__main__":
    run_phase3("data/insights.json", "groww", "2026-W24")
