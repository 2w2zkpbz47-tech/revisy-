import os
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
AI_API_KEY = os.getenv("AI_API_KEY")
AI_BASE_URL = os.getenv("AI_BASE_URL", "https://api.x.ai/v1")
AI_MODEL = os.getenv("AI_MODEL", "grok-beta")

# Your subjects
SUBJECTS = [
    "english-language",
    "english-literature",
    "maths",
    "combined-science",
    "history",
    "sociology",
    "citizenship",
    "business"
]

# Priority based on your October mocks
PRIORITY = {
    "english-literature": 5,   # U
    "maths": 5,                # 2
    "history": 4,              # 2
    "citizenship": 4,          # 1
    "english-language": 3,     # 3+
    "combined-science": 3,     # 3,3
    "sociology": 2,            # 3
    "business": 2
}

# January Mock Exam dates (from your timetable)
MOCK_EXAMS = {
    "2027-01-18": ["Combined Science Biology"],
    "2027-01-19": ["Maths Non-Calculator"],
    "2027-01-20": ["English Literature"],
    "2027-01-21": ["Combined Science Chemistry"],
    "2027-01-22": ["English Language"],
    "2027-01-25": ["Combined Science Physics"],
    "2027-01-26": ["Maths Calculator"],
    "2027-01-29": ["Maths Calculator"]
}