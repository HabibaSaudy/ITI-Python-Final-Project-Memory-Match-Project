"""Handle reading and writing leaderboard data using JSON."""

import json
import os
from datetime import datetime


def read_results(path):
    """Read leaderboard records from a JSON file.

    Args:
        path (str or Path): Location of the JSON file.

    Returns:
        list: Loaded leaderboard records, or an empty list
              if the file does not exist.

    Raises:
        OSError: If the file cannot be accessed.
        ValueError: If the JSON structure is not a list.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            results = json.load(file)
        if not isinstance(results, list):
            raise ValueError
        return results
    except FileNotFoundError:
        return []
    except ValueError:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        os.replace(path, f"{path}.{stamp}.corrupt")
        return []


def load_results(path):
    """Load leaderboard records while handling file access errors.

    Args:
        path (str or Path): Location of the JSON file.

    Returns:
        list: Loaded records, or an empty list if an OS error occurs.
    """    
    try:
        return read_results(path)
    except OSError:
        return []


def save_result(path, result):
    """Append a leaderboard record and save the updated JSON file.

    A temporary file is used before replacing the original file.

    Args:
        path (str or Path): Destination JSON file.
        result (dict): New leaderboard record.

    Returns:
        bool: True if saving succeeds, False otherwise.
    """    
    try:
        results = read_results(path)    
        results.append(result)
        temp = f"{path}.tmp"
        with open(temp, "w", encoding="utf-8") as file:
            json.dump(results, file, indent=4)
        os.replace(temp, path)
        return True
    except OSError:
        return False