import os
import json
import requests

MCP_SERVER_URL = "https://mcp-server-production-e3f0.up.railway.app"

def append_to_doc(doc_id: str, markdown_content: str) -> str:
    """
    Sends the markdown payload to the custom Google Docs MCP Server.
    """
    print(f"Calling MCP Server to append to Doc: {doc_id}")
    url = f"{MCP_SERVER_URL}/append_to_doc"
    payload = {
        "doc_id": doc_id,
        "content": markdown_content
    }
    
    headers = {}
    api_key = os.environ.get("API_SECRET_KEY")
    if api_key:
        headers["X-API-Key"] = api_key

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        print("MCP /append_to_doc Success.")
        return response.json()
    except Exception as e:
        print(f"MCP /append_to_doc Failed: {e}")
        # If it returns a validation error or 400+, print the text
        if hasattr(e, 'response') and e.response:
            print(f"Response: {e.response.text}")
        return None

def create_email_draft(to_email: str, subject: str, html_body: str) -> str:
    """
    Sends the email payload to the custom Gmail MCP Server.
    """
    print(f"Calling MCP Server to draft email for: {to_email}")
    url = f"{MCP_SERVER_URL}/create_email_draft"
    payload = {
        "to": to_email,
        "subject": subject,
        "body": html_body
    }
    
    headers = {}
    api_key = os.environ.get("API_SECRET_KEY")
    if api_key:
        headers["X-API-Key"] = api_key

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        print("MCP /create_email_draft Success.")
        return response.json()
    except Exception as e:
        print(f"MCP /create_email_draft Failed: {e}")
        if hasattr(e, 'response') and e.response:
            print(f"Response: {e.response.text}")
        return None
