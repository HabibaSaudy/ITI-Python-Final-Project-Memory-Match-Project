"""Provide leaderboard filtering, ranking operations and leaderboard record validation."""

def is_valid(record):
    """Check whether a leaderboard record has valid field types.

    Args:
        record (dict): Leaderboard record to validate.

    Returns:
        bool: True if the record has the required field types.
    """    
    return (isinstance(record, dict)
            and isinstance(record.get("Player Name"), str)
            and all(isinstance(record.get(k), int)
                    for k in ("Score", "Time", "Attempts")))

def rank_results(results, difficulty):
    """Filter and rank leaderboard records by difficulty.

    Records are sorted by descending score, then ascending
    completion time and number of attempts.

    Args:
        results (list): List of leaderboard records.
        difficulty (str): Difficulty level to filter by.

    Returns:
        list: Valid leaderboard records in ranked order.
    """    
    ranking = []
    for result in results:
        if is_valid(result) and  result.get("Difficulty") == difficulty:
            ranking.append(result)

    return sorted(ranking, key=lambda x : (-x["Score"], x["Time"], x["Attempts"]))