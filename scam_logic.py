import re

SUSPICIOUS_KEYWORDS = [
    "winner", "urgent", "limited time", "claim now", "password", 
    "pin", "verify account", "send money", "mpesa", "guaranteed profit", 
    "investment opportunity", "registration fee", "act now", "congratulations",
    "selected", "prize", "lottery", "cash prize", "bank details", "credit card",
    "social security", "irs", "tax return", "crypto", "bitcoin", "wallet",
    "free money", "risk free", "gift card", "click here", "login", "update payment"
]

def analyze_message(message, category):
    """
    Analyzes a message based on rule-based logic and returns risk score, classification, and reasons.
    """
    score = 0
    reasons = []
    message_lower = message.lower()

    # 1. Keyword detection
    detected_keywords = []
    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in message_lower:
            detected_keywords.append(keyword)
            score += 15  # Each keyword adds 15 to the score

    if detected_keywords:
        reasons.append(f"Contains suspicious keywords: {', '.join(detected_keywords)}")

    # 2. Check for URLs
    url_pattern = re.compile(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+')
    urls = url_pattern.findall(message)
    if urls:
        score += 20
        reasons.append("Contains links/URLs which may lead to phishing sites.")

    # 3. Urgency tactics
    urgency_words = ["urgent", "immediately", "act now", "limited time", "today only", "expire"]
    urgency_detected = any(word in message_lower for word in urgency_words)
    if urgency_detected:
        score += 10
        reasons.append("Uses urgency tactics to rush decision making.")
        
    # 4. Sensitive info requests
    sensitive_words = ["password", "pin", "ssn", "social security", "credit card", "bank account", "verify"]
    sensitive_detected = any(word in message_lower for word in sensitive_words)
    if sensitive_detected:
        score += 25
        reasons.append("Requests sensitive personal or financial information.")

    # 5. Category-specific rules
    if category == "Job Offer":
        if "registration fee" in message_lower or "pay to work" in message_lower or "western union" in message_lower:
            score += 30
            reasons.append("Job offers asking for upfront payments or registration fees are highly suspicious.")
        if "guaranteed" in message_lower:
            score += 15
            reasons.append("Promises of guaranteed jobs or income are often unrealistic.")
    elif category == "Investment Opportunity":
        if "guaranteed profit" in message_lower or "risk free" in message_lower or "high return" in message_lower:
            score += 30
            reasons.append("Investments promising high returns with no risk are typical hallmarks of a scam.")

    # Normalize score to max 100
    score = min(score, 100)

    # Classification
    if score <= 30:
        classification = "Safe"
        if not reasons:
            reasons.append("No suspicious patterns detected.")
    elif score <= 60:
        classification = "Suspicious"
    else:
        classification = "Likely Scam"

    return {
        "score": score,
        "classification": classification,
        "reasons": reasons
    }
