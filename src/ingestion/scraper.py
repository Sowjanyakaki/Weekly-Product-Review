import json
import os
import argparse
from datetime import datetime, timedelta
from google_play_scraper import Sort, reviews
import emoji

def fetch_reviews(app_id: str, weeks: int = 8, max_count: int = 5000):
    """
    Fetches reviews for the specified Google Play app.
    
    Args:
        app_id (str): The Google Play app package name (e.g., 'com.nextbillion.groww').
        weeks (int): Number of weeks to look back.
        max_count (int): Max number of reviews to fetch to avoid long running jobs.
        
    Returns:
        list: A list of review dictionaries.
    """
    print(f"Fetching reviews for {app_id} (last {weeks} weeks)...")
    
    cutoff_date = datetime.now() - timedelta(weeks=weeks)
    
    fetched_reviews = []
    continuation_token = None
    
    while len(fetched_reviews) < max_count:
        result, continuation_token = reviews(
            app_id,
            lang='en', # Language
            country='in', # Country, Groww is primarily India
            sort=Sort.NEWEST, # We want newest first to filter by date
            count=100, # Batch size
            continuation_token=continuation_token
        )
        
        if not result:
            break
            
        for review in result:
            content = review.get('content', '')
            if not content:
                continue
                
            # Filter short reviews
            if len(content.split()) < 8:
                continue
                
            # Filter reviews with emojis
            if emoji.emoji_count(content) > 0:
                continue
            
            # Check date cutoff
            review_date = review.get('at')
            if review_date and review_date < cutoff_date:
                # Since we are sorting by NEWEST, once we hit an older review, we can stop entirely
                print(f"Reached cutoff date ({cutoff_date.date()}). Fetched {len(fetched_reviews)} reviews.")
                return fetched_reviews
                
            fetched_reviews.append({
                'content': review.get('content'),
                'score': review.get('score'),
                'at': review_date.isoformat() if review_date else None
            })
            
            if len(fetched_reviews) >= max_count:
                print(f"Reached max count of {max_count} reviews.")
                return fetched_reviews
                
        if not continuation_token:
            break
            
    print(f"Finished fetching. Total reviews: {len(fetched_reviews)}")
    return fetched_reviews

def save_reviews(data: list, output_file: str):
    """Saves the reviews to a JSON file."""
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(data)} reviews to {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scrape Google Play reviews.")
    parser.add_argument('--app', type=str, default='com.nextbillion.groww', help="Google Play app package name")
    parser.add_argument('--weeks', type=int, default=8, help="Number of weeks to look back")
    parser.add_argument('--out', type=str, default='data/raw_reviews.json', help="Output JSON file path")
    
    args = parser.parse_args()
    
    # Run fetcher
    data = fetch_reviews(args.app, args.weeks)
    
    # Save data
    save_reviews(data, args.out)
