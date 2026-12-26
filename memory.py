import json
import os
from datetime import datetime


MEMORY_FILE = "data/feedback_memory.json"


def load_memory():
    """
    Load previously saved feedback.
    """

    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_feedback(finding, feedback):
    """
    Save user feedback about a SpendWise recommendation.
    """

    memory = load_memory()

    feedback_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "finding_type": finding.get("type", "unknown"),
        "category": finding.get("category", "unknown"),
        "feedback": feedback
    }

    memory.append(feedback_entry)

    os.makedirs("data", exist_ok=True)

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4)

    return feedback_entry


def get_feedback_summary():
    """
    Return basic information about previous user feedback.
    """

    memory = load_memory()

    useful = sum(
        1 for item in memory
        if item["feedback"] == "useful"
    )

    not_useful = sum(
        1 for item in memory
        if item["feedback"] == "not_useful"
    )

    return {
        "total_feedback": len(memory),
        "useful": useful,
        "not_useful": not_useful
    }