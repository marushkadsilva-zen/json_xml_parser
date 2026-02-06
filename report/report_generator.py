def generate_report(users):
    total = len(users)
    avg_score = sum(u["score"] for u in users) / total

    return {
        "total_users": total,
        "average_score": avg_score
    }
