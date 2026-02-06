def score_filter(min_score):
    def filter_user(user):
        return user["score"] >= min_score
    return filter_user
