import json
import os
from datetime import datetime

# The data folder sits next to app.py
BASE_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FOLDER = os.path.join(BASE_FOLDER, "data")


def load_json(filename):
    # Read a list from data/<filename>. Create the file with [] if missing.
    os.makedirs(DATA_FOLDER, exist_ok=True)
    path = os.path.join(DATA_FOLDER, filename)
    if not os.path.exists(path):
        save_json(filename, [])
        return []
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []   # broken file: start again with an empty list


def save_json(filename, data):
    os.makedirs(DATA_FOLDER, exist_ok=True)
    path = os.path.join(DATA_FOLDER, filename)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def next_id(prefix, items, key, start):
    # Auto-increment: find the highest number used and add 1.
    # Example: prefix "BK", highest "BK1004" -> returns "BK1005"
    highest = start - 1
    for item in items:
        number = int(item[key][len(prefix):])
        if number > highest:
            highest = number
    return prefix + str(highest + 1)


def current_time_text():
    return datetime.now().strftime("%Y-%m-%d %H:%M")
