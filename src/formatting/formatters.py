def generate_markdown_report(product: str, week_id: str, insights: list) -> str:
    """
    Generates a Markdown string for the Google Doc payload.
    """
    md = []
    md.append(f"## Pulse Report: {week_id} ({product.capitalize()})")
    md.append("")
    md.append("**Period:** Last 8-12 weeks (rolling window)")
    md.append("")
    md.append("### Top Themes")
    
    for i, insight in enumerate(insights[:5]): # Top 5 themes
        theme = insight.get('theme', 'Unknown Theme')
        action = insight.get('action_idea', '')
        md.append(f"- **{theme}** — {action}")
        
    md.append("")
    md.append("### Real User Quotes")
    for insight in insights[:3]:
        quotes = insight.get('quotes', [])
        if quotes:
            # Add just the first valid quote for the top 3 themes
            md.append(f"- *\"{quotes[0]}\"*")
            
    md.append("")
    md.append("---")
    md.append("")
    
    return "\n".join(md)

def generate_email_text(product: str, week_id: str, insights: list, doc_url: str) -> str:
    """
    Generates a neat HTML dashboard string for the Gmail teaser.
    """
    html = f"""
    <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; background-color: #f4f7f6; padding: 20px; border-radius: 8px;">
        <div style="background-color: #ffffff; padding: 20px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <h2 style="color: #2c3e50; margin-top: 0; border-bottom: 2px solid #3498db; padding-bottom: 10px;">{product.capitalize()} — Pulse Dashboard</h2>
            <p style="color: #7f8c8d; font-size: 14px;"><strong>Week:</strong> {week_id}</p>
            
            <h3 style="color: #34495e; margin-top: 20px;">Top Themes</h3>
            <div style="display: flex; flex-direction: column; gap: 15px;">
    """
    
    for i, insight in enumerate(insights[:4]):
        theme = insight.get('theme', 'Unknown Theme')
        size = insight.get('cluster_size', 0)
        action = insight.get('action_idea', '')
        
        html += f"""
                <div style="background-color: #f8f9fa; padding: 15px; border-left: 5px solid #3498db; border-radius: 4px;">
                    <h4 style="margin: 0 0 5px 0; color: #2980b9;">{theme}</h4>
                    <p style="margin: 0 0 5px 0; font-size: 13px; color: #34495e;"><strong>Mentions:</strong> {size}</p>
                    <p style="margin: 0; font-size: 13px; color: #555;"><strong>Suggested Action:</strong> {action}</p>
                </div>
        """
        
    html += f"""
            </div>
            
            <div style="margin-top: 30px; text-align: center;">
                <a href="{doc_url}" style="background-color: #3498db; color: white; padding: 12px 24px; text-decoration: none; border-radius: 4px; font-weight: bold; display: inline-block;">View Full Report in Docs</a>
            </div>
        </div>
    </div>
    """
    
    return html
