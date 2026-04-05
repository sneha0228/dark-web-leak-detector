from config import KEYWORDS, TARGET_EMAILS

def detect_threats(data):
    alerts = []
    keyword_count = {}

    for line in data:
        line_lower = line.lower()

        for keyword in KEYWORDS:
            if keyword in line_lower:
                alerts.append(f"[KEYWORD] {keyword} -> {line.strip()}")
                keyword_count[keyword] = keyword_count.get(keyword, 0) + 1

        for email in TARGET_EMAILS:
            if email in line_lower:
                alerts.append(f"[EMAIL] {email} → {line.strip()}")

    return alerts, keyword_count