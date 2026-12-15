# Topic lists tailored to your exam content

TOPICS = {
    "maths": [
        "Number - Place Value",
        "Number - Fractions",
        "Number - Decimals & Percentages",
        "Number - Ratio & Proportion",
        "Algebra - Expressions",
        "Algebra - Equations",
        "Algebra - Sequences",
        "Algebra - Graphs",
        "Geometry - Angles",
        "Geometry - Area & Perimeter",
        "Geometry - Volume",
        "Geometry - Pythagoras",
        "Probability",
        "Statistics - Averages",
        "Statistics - Charts & Graphs"
    ],
    "english-language": [
        "Language Paper 1 - Reading",
        "Language Paper 1 - Writing (Creative)",
        "Language Paper 2 - Reading",
        "Language Paper 2 - Writing (Transactional)",
        "Language Techniques",
        "Structure & Form",
        "Comparing Texts"
    ],
    "english-literature": [
        "Macbeth - Plot & Characters",
        "Macbeth - Themes",
        "Macbeth - Key Quotes",
        "A Christmas Carol - Plot & Characters",
        "A Christmas Carol - Themes",
        "An Inspector Calls - Plot & Characters",
        "An Inspector Calls - Themes",
        "Poetry - Power & Conflict",
        "Unseen Poetry"
    ],
    "combined-science": [
        "Biology - Cells",
        "Biology - Organisation",
        "Biology - Infection & Response",
        "Biology - Bioenergetics",
        "Chemistry - Atomic Structure",
        "Chemistry - Bonding",
        "Chemistry - Quantitative Chemistry",
        "Chemistry - Chemical Changes",
        "Physics - Energy",
        "Physics - Electricity",
        "Physics - Particle Model",
        "Physics - Atomic Structure",
        "Physics - Forces"
    ],
    "history": [
        "Medicine Through Time",
        "Elizabethan England",
        "Nazi Germany",
        "Native Americans"
    ],
    "sociology": [
        "Families & Households",
        "Education",
        "Crime & Deviance",
        "Social Stratification",
        "Research Methods"
    ],
    "citizenship": [
        "Theme A",
        "Theme B",
        "Theme C",
        "Theme D",
        "Theme E"
    ],
    "business": [
        "Business Ownership",
        "Marketing",
        "Finance",
        "Operations",
        "Human Resources"
    ]
}

def get_topics(subject: str) -> list:
    return TOPICS.get(subject.lower(), [])