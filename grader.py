def grade_easy(response: str) -> float:
    r = response.lower()
    if "arrive" in r and "apologize" in r:
        return 1.0
    elif "arrive" in r:
        return 0.7
    return 0.0

def grade_medium(response: str) -> float:
    r = response.lower()
    if "charge" in r and "refund" in r:
        return 1.0
    elif "charge" in r:
        return 0.7
    return 0.0

def grade_hard(response: str) -> float:
    r = response.lower()
    if "refund" in r and ("process" in r or "approve" in r):
        return 1.0
    elif "refund" in r:
        return 0.7
    return 0.0