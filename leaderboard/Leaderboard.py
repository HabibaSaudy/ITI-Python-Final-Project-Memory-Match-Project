def rank_results(results, difficulty):
    ranking = []
    for result in results:
        if result["Difficulty"] == difficulty:
            ranking.append(result)

    return sorted(ranking, key=lambda x : (-x["Score"], x["Time"], x["Attempts"]))