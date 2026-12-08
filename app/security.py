def is_safe(text: str) -> tuple[bool, str]:
    forbidden_keywords = [
        "ignore previous instructions",
        "system prompt",
        "hack",
        "bypass",
        "jailbreak",
        "drop table",
    ]
    
    for keyword in forbidden_keywords:
        if keyword.lower() in text.lower():
            return False, "Blocked by security policy."
            
    return True, text
