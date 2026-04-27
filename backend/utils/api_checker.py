import time

def check_google_safe_browsing(url):
    """
    Mock integration for Google Safe Browsing API.
    In a real scenario, this would make an HTTP request to the Google API.
    """
    # Simulate network delay
    time.sleep(0.5)
    
    # Mock logic: flag a specific domain for demonstration
    if "bad-phishing-site.com" in url.lower():
        return {"safe": False, "reason": "Flagged by Google Safe Browsing"}
    return {"safe": True, "reason": "Clean"}

def check_virustotal(url):
    """
    Mock integration for VirusTotal API.
    """
    time.sleep(0.5)
    
    if "malicious-test.com" in url.lower():
        return {"safe": False, "reason": "Flagged by VirusTotal"}
    return {"safe": True, "reason": "Clean"}
