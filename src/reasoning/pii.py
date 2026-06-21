import re

def scrub_text(text: str) -> str:
    """
    Scrub PII (Emails, Phone Numbers) from the provided text.
    
    Args:
        text (str): The raw review text.
        
    Returns:
        str: The sanitized text.
    """
    if not text:
        return text
        
    # Redact Emails
    # Simple regex for email: text@domain.com
    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    text = re.sub(email_pattern, '[EMAIL REDACTED]', text)
    
    # Redact Phone Numbers
    # Looks for sequences of 10 or more digits, with optional separators like spaces, dashes, or +
    phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    text = re.sub(phone_pattern, '[PHONE REDACTED]', text)
    
    return text

if __name__ == "__main__":
    # Quick test
    sample = "Call me at +91-9876543210 or email test.user123@gmail.com for help!"
    print(f"Original: {sample}")
    print(f"Scrubbed: {scrub_text(sample)}")
