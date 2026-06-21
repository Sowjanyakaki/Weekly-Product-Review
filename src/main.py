import os
import sys
import json
import argparse
from datetime import datetime
from dotenv import load_dotenv

# Ensure the parent directory is in the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ingestion.scraper import fetch_reviews
from reasoning.pii import scrub_text
from reasoning.clustering import cluster_reviews
from reasoning.llm import process_all_clusters
from formatting.formatters import generate_markdown_report, generate_email_text
from delivery.mcp_client import append_to_doc, create_email_draft
from delivery.audit import has_run, record_run

def get_week_id():
    now = datetime.now()
    return f"{now.year}-W{now.isocalendar()[1]:02d}"

def main():
    parser = argparse.ArgumentParser(description="Weekly Product Review Pulse")
    parser.add_argument("--app_id", type=str, default="com.nextbillion.groww", help="Google Play App ID")
    parser.add_argument("--weeks", type=int, default=8, help="Number of weeks to look back")
    args = parser.parse_args()
    
    load_dotenv()
    
    product_name = args.app_id.split(".")[-1]
    week_id = get_week_id()
    
    print(f"=== Starting Weekly Product Review Pulse for {product_name} ({week_id}) ===")
    
    # Check Idempotency First
    if has_run(product_name, week_id):
        print(f"A report for {product_name} {week_id} has already been processed and sent.")
        print("Halting pipeline to prevent duplicate reports.")
        return
        
    os.makedirs("data", exist_ok=True)
    raw_file = f"data/raw_reviews_{week_id}.json"
    
    # ---------------------------------------------------------
    # PHASE 1: INGESTION
    # ---------------------------------------------------------
    print("\n--- PHASE 1: INGESTION ---")
    try:
        reviews = fetch_reviews(args.app_id, args.weeks)
        if not reviews:
            print("No reviews found. Halting pipeline.")
            return
            
        with open(raw_file, 'w', encoding='utf-8') as f:
            json.dump(reviews, f, indent=2, ensure_ascii=False)
        print(f"Ingestion complete. Downloaded {len(reviews)} reviews.")
    except Exception as e:
        print(f"Ingestion failed: {e}")
        return
        
    # ---------------------------------------------------------
    # PHASE 2: DATA PROCESSING & REASONING
    # ---------------------------------------------------------
    print("\n--- PHASE 2: REASONING ---")
    try:
        print("Scrubbing PII...")
        for r in reviews:
            r['content'] = scrub_text(r.get('content', ''))
            
        print("Clustering reviews...")
        clustered_df = cluster_reviews(reviews)
        if clustered_df.empty:
            print("Clustering failed. Halting pipeline.")
            return
            
        print("Synthesizing insights via Groq...")
        insights = process_all_clusters(clustered_df)
        if not insights:
            print("LLM Synthesis failed to generate insights. Halting.")
            return
            
        insights_file = f"data/insights_{week_id}.json"
        with open(insights_file, 'w', encoding='utf-8') as f:
            json.dump(insights, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Reasoning Phase failed: {e}")
        return
        
    # ---------------------------------------------------------
    # PHASE 3: FORMATTING & DELIVERY
    # ---------------------------------------------------------
    print("\n--- PHASE 3: DELIVERY ---")
    try:
        md_content = generate_markdown_report(product_name, week_id, insights)
        doc_url_placeholder = "https://docs.google.com/document/d/your-doc-id/edit"
        email_content = generate_email_text(product_name, week_id, insights, doc_url_placeholder)
        
        target_doc_id = os.environ.get("TEST_DOC_ID")
        target_email = os.environ.get("TEST_TO_EMAIL")
        
        doc_res = None
        email_res = None
        
        if target_doc_id:
            print(f"Sending to Docs MCP ({target_doc_id})...")
            doc_res = append_to_doc(target_doc_id, md_content)
        else:
            print("Skipping Docs delivery (TEST_DOC_ID not set in .env)")
            
        if target_email:
            print(f"Sending to Gmail MCP ({target_email})...")
            email_res = create_email_draft(target_email, f"Pulse Report - {week_id}", email_content)
        else:
            print("Skipping Email delivery (TEST_TO_EMAIL not set in .env)")
            
        if doc_res or email_res:
            print("Recording run in audit log...")
            record_run(product_name, week_id, doc_res, email_res)
            
        print("\n=== PIPELINE COMPLETE ===")
        
    except Exception as e:
        print(f"Delivery Phase failed: {e}")
        return

if __name__ == "__main__":
    main()
