def get_status(score):
    if score >= 80:
        return "active"
    elif score >= 60:
        return "inactive"
    else:
        return "unknown"
