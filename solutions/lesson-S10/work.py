def retryable(state):
    return state in ["queued","failed"]
