import re
from urllib.parse import urlparse

def extract_url_features(url):
    """
    Extracts heuristic features from a given URL.
    Returns a dictionary of features.
    """
    if not url.startswith('http://') and not url.startswith('https://'):
        # For parsing purposes, add http:// if no scheme is present
        parsed_url = urlparse('http://' + url)
    else:
        parsed_url = urlparse(url)
    
    features = {}
    
    # 1. URL length (>75 chars is suspicious)
    features['url_length'] = len(url)
    features['is_long_url'] = int(len(url) > 75)
    
    # 2. Detect "@" symbol
    features['has_at_symbol'] = int('@' in url)
    
    # 3. Count number of subdomains (rough estimate by counting dots in netloc)
    # A normal domain like "example.com" has 1 dot. "sub.example.com" has 2 dots.
    netloc = parsed_url.netloc
    features['num_dots'] = netloc.count('.')
    features['has_multiple_subdomains'] = int(features['num_dots'] > 2)
    
    # 4. Detect IP address in URL
    ip_pattern = re.compile(
        r'(([01]?\d\d?|2[0-4]\d|25[0-5])\.){3}([01]?\d\d?|2[0-4]\d|25[0-5])'
    )
    features['has_ip_address'] = int(bool(ip_pattern.search(netloc)))
    
    # 5. Check HTTPS usage
    features['is_https'] = int(url.startswith('https://'))
    
    # 6. Detect phishing keywords
    suspicious_keywords = ["login", "verify", "update", "bank", "password", "secure", "account", "signin"]
    features['has_suspicious_keywords'] = int(any(keyword in url.lower() for keyword in suspicious_keywords))
    
    return features
