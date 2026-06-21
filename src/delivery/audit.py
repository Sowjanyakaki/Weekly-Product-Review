import os
import json
from datetime import datetime

AUDIT_FILE = "data/audit_log.json"

def has_run(product: str, week_id: str) -> bool:
    """
    Checks if a pulse for the given product and week has already been completed.
    """
    if not os.path.exists(AUDIT_FILE):
        return False
        
    try:
        with open(AUDIT_FILE, 'r') as f:
            logs = json.load(f)
    except Exception:
        return False
        
    run_id = f"{product}_{week_id}"
    for log in logs:
        if log.get('run_id') == run_id:
            return True
            
    return False

def record_run(product: str, week_id: str, doc_res: dict, email_res: dict):
    """
    Records a successful run to prevent future duplication.
    """
    logs = []
    if os.path.exists(AUDIT_FILE):
        try:
            with open(AUDIT_FILE, 'r') as f:
                logs = json.load(f)
        except Exception:
            pass
            
    run_id = f"{product}_{week_id}"
    
    logs.append({
        "run_id": run_id,
        "timestamp": datetime.now().isoformat(),
        "doc_response": doc_res,
        "email_response": email_res
    })
    
    os.makedirs(os.path.dirname(AUDIT_FILE), exist_ok=True)
    with open(AUDIT_FILE, 'w') as f:
        json.dump(logs, f, indent=2)
