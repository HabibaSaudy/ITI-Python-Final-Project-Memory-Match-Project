import json

def load_results(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_result(path, result):
    results = load_results(path)
    results.append(result)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)