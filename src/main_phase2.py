import json
import os
from reasoning.pii import scrub_text
from reasoning.clustering import cluster_reviews
from reasoning.llm import process_all_clusters

def run_phase2(input_file: str, output_file: str):
    print(f"--- Starting Phase 2 Processing ---")
    
    # 1. Load Data
    print(f"Loading data from {input_file}...")
    with open(input_file, 'r', encoding='utf-8') as f:
        reviews = json.load(f)
        
    print(f"Loaded {len(reviews)} reviews.")
    
    # 2. PII Scrubbing
    print("Scrubbing PII...")
    for review in reviews:
        review['content'] = scrub_text(review['content'])
        
    # 3. Clustering
    print("Clustering reviews...")
    clustered_df = cluster_reviews(reviews)
    
    if clustered_df.empty:
        print("No clusters generated.")
        return
        
    # 4. LLM Synthesis
    print("Synthesizing insights using Groq...")
    try:
        insights = process_all_clusters(clustered_df)
    except Exception as e:
        print(f"Failed to synthesize insights: {e}")
        return
        
    # 5. Save Output
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(insights, f, indent=2, ensure_ascii=False)
        
    print(f"Phase 2 complete. Insights saved to {output_file}")
    
if __name__ == "__main__":
    input_path = "data/raw_reviews.json"
    output_path = "data/insights.json"
    run_phase2(input_path, output_path)
