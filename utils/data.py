import json
from pathlib import Path
from datetime import datetime

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

def get_user_path(user_id: int) -> Path:
    return DATA_DIR / f"{user_id}.json"

def load_user(user_id: int) -> dict:
    path = get_user_path(user_id)
    if not path.exists():
        return {
            "streak": 0,
            "last_checkin": None,
            "total_sessions": 0,
            "minutes_revised": 0,
            "topics": {},          # topic_id: {score, attempts, last_practised, mastery}
            "weak_topics": [],
            "completed_topics": []
        }
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_user(user_id: int, data: dict):
    path = get_user_path(user_id)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def update_topic_performance(user_id: int, topic: str, score: float):
    """score should be between 0 and 1"""
    data = load_user(user_id)
    
    if topic not in data["topics"]:
        data["topics"][topic] = {
            "attempts": 0,
            "total_score": 0,
            "last_practised": None,
            "mastery": "struggling"
        }
    
    t = data["topics"][topic]
    t["attempts"] += 1
    t["total_score"] += score
    t["last_practised"] = datetime.utcnow().isoformat()
    
    average = t["total_score"] / t["attempts"]
    
    if average >= 0.85:
        t["mastery"] = "mastered"
    elif average >= 0.7:
        t["mastery"] = "secure"
    elif average >= 0.5:
        t["mastery"] = "developing"
    else:
        t["mastery"] = "struggling"
    
    # Update weak topics list
    data["weak_topics"] = [
        topic for topic, info in data["topics"].items()
        if info["mastery"] in ["struggling", "developing"]
    ]
    
    save_user(user_id, data)
    return t["mastery"]