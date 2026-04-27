from flask import Flask, request, jsonify
from flask_cors import CORS
from utils.url_features import extract_url_features
from utils.api_checker import check_google_safe_browsing, check_virustotal
from utils.ml_model import phishing_model

app = Flask(__name__)
CORS(app) # Enable CORS for all routes so React frontend can communicate

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    
    if not data or 'input' not in data:
        return jsonify({"error": "No input provided. Please provide a URL or text."}), 400
        
    user_input = data['input'].strip()
    
    # Very basic validation: if there's space, we treat it as text (emails/messages).
    # If there's no space and it looks like a URL, treat it as a URL.
    is_url = " " not in user_input and ("." in user_input or "http" in user_input)
    
    if not is_url:
        # Simple text analysis
        suspicious_keywords = ["login", "verify", "update", "bank", "password", "urgent", "click here", "prize"]
        found_keywords = [kw for kw in suspicious_keywords if kw in user_input.lower()]
        
        if found_keywords:
            return jsonify({
                "status": "Suspicious",
                "confidence": 0.7 + (len(found_keywords) * 0.05),
                "reasons": [f"Contains suspicious keywords: {', '.join(found_keywords)}"]
            })
        else:
            return jsonify({
                "status": "Safe",
                "confidence": 0.9,
                "reasons": ["No suspicious keywords detected in text."]
            })
            
    # URL Analysis Logic
    url = user_input
    reasons = []
    
    # 1. API Checks (Mock)
    gsb_result = check_google_safe_browsing(url)
    if not gsb_result['safe']:
        reasons.append(gsb_result['reason'])
        
    vt_result = check_virustotal(url)
    if not vt_result['safe']:
        reasons.append(vt_result['reason'])
        
    if not gsb_result['safe'] or not vt_result['safe']:
        return jsonify({
            "status": "Phishing",
            "confidence": 0.99,
            "reasons": reasons
        })
        
    # 2. ML Prediction and Heuristics
    features = extract_url_features(url)
    prob = phishing_model.predict_proba(features)
    
    # Compile reasons based on features
    if features['has_ip_address']:
        reasons.append("URL uses an IP address instead of a domain name.")
    if features['has_at_symbol']:
        reasons.append("URL contains an '@' symbol, which can hide the real domain.")
    if features['is_long_url']:
        reasons.append(f"URL is unusually long ({features['url_length']} characters).")
    if not features['is_https']:
        reasons.append("URL does not use secure HTTPS.")
    if features['has_suspicious_keywords']:
        reasons.append("URL contains keywords commonly used in phishing attacks.")
    if features['has_multiple_subdomains']:
        reasons.append(f"URL has an unusually high number of subdomains ({features['num_dots']} dots).")
        
    # Determine status based on probability
    if prob >= 0.7:
        status = "Phishing"
        if not reasons:
            reasons.append("Machine learning model flagged this URL as high risk.")
    elif prob >= 0.4:
        status = "Suspicious"
        if not reasons:
            reasons.append("Machine learning model detected suspicious patterns.")
    else:
        status = "Safe"
        if not reasons:
            reasons.append("No significant threats detected. Appears to be a standard URL.")
        
    return jsonify({
        "status": status,
        "confidence": float(prob) if status != "Safe" else 1.0 - float(prob),
        "reasons": reasons
    })

if __name__ == '__main__':
    # Run the app locally
    app.run(debug=True, port=5000)
