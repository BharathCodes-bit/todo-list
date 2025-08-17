# storage.py
# Functions for saving and loading tasks from a JSON file

import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    """Load tasks from the JSON file."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)