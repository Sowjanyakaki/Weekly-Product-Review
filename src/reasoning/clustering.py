import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import umap
import hdbscan

def cluster_reviews(reviews_data: list) -> pd.DataFrame:
    """
    Cluster a list of review dictionaries using BGE embeddings, UMAP, and HDBSCAN.
    
    Args:
        reviews_data (list): List of dictionaries containing 'content'.
        
    Returns:
        pd.DataFrame: DataFrame containing original reviews plus 'cluster_id'.
    """
    if not reviews_data:
        return pd.DataFrame()
        
    df = pd.DataFrame(reviews_data)
    
    # Check if content exists
    if 'content' not in df.columns:
        raise ValueError("Input data must contain a 'content' field.")
        
    texts = df['content'].tolist()
    
    # 1. Generate Embeddings using BGE Model
    print("Generating embeddings using BAAI/bge-small-en-v1.5...")
    model = SentenceTransformer('BAAI/bge-small-en-v1.5')
    embeddings = model.encode(texts, show_progress_bar=True)
    
    # 2. Dimensionality Reduction with UMAP
    # UMAP parameters can be tuned depending on the size of the dataset
    print("Reducing dimensionality with UMAP...")
    umap_model = umap.UMAP(
        n_neighbors=15,
        n_components=5,
        min_dist=0.0,
        metric='cosine',
        random_state=42
    )
    umap_embeddings = umap_model.fit_transform(embeddings)
    
    # 3. Density-Based Clustering with HDBSCAN
    print("Clustering with HDBSCAN...")
    hdbscan_model = hdbscan.HDBSCAN(
        min_cluster_size=5,
        metric='euclidean',
        cluster_selection_method='eom'
    )
    cluster_labels = hdbscan_model.fit_predict(umap_embeddings)
    
    # Add back to DataFrame
    df['cluster_id'] = cluster_labels
    
    print(f"Found {len(set(cluster_labels)) - (1 if -1 in cluster_labels else 0)} clusters. (-1 is noise)")
    return df

if __name__ == "__main__":
    # Test script if executed directly
    sample_data = [
        {"content": "The app crashes every time I try to buy stocks. Very frustrating."},
        {"content": "Terrible performance during market open hours, it always hangs."},
        {"content": "Love the UI, very clean and easy to use for beginners."},
        {"content": "Customer support is nonexistent, I've been waiting 3 days."},
        {"content": "Great app for mutual funds!"},
        {"content": "Why is the brokerage so high compared to others?"},
        {"content": "Navigation is smooth and portfolio tracking is excellent."}
    ]
    
    res_df = cluster_reviews(sample_data)
    print(res_df[['content', 'cluster_id']])
