def add_attempt(score: float, history=[]):
    """Append score to history and return the list without leaking across calls."""
    # Bug: mutable default argument [] is shared between independent calls.
    history.append(score)
    return history
