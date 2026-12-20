
def calculate_priority(importance, market_demand):
    """
    Calculate learning priority from:
    1. Skill importance
    2. Job market demand

    Both inputs are expected on a 0-100 scale.
    """

    importance = max(0, min(float(importance), 100))
    market_demand = max(0, min(float(market_demand), 100))

    priority = (
        importance * 0.60 +
        market_demand * 0.40
    )

    return round(priority, 2)


# Starter learning map.
# Durations are planning estimates, not guarantees.
LEARNING_MAP = {
    "python": {
        "duration_weeks": 3,
        "topics": [
            "Python basics",
            "Functions and OOP",
            "NumPy and Pandas",
            "Python projects"
        ]
    },

    "machine learning": {
        "duration_weeks": 4,
        "topics": [
            "Supervised learning",
            "Unsupervised learning",
            "Model evaluation",
            "Scikit-learn project"
        ]
    },

    "sql": {
        "duration_weeks": 2,
        "topics": [
            "SELECT and filtering",
            "GROUP BY and joins",
            "Subqueries",
            "SQL practice project"
        ]
    },

    "tensorflow": {
        "duration_weeks": 3,
        "topics": [
            "TensorFlow basics",
            "Neural networks",
            "Model training",
            "Deep learning project"
        ]
    },

    "docker": {
        "duration_weeks": 2,
        "topics": [
            "Containers",
            "Images and Dockerfile",
            "Ports and volumes",
            "Deploy an ML application"
        ]
    }
}


def generate_skill_gap_report(career_result):
    """
    Convert career engine recommendations
    into a prioritized learning roadmap.
    """

    recommendations = career_result.get(
        "recommendations", []
    )

    roadmap = []

    for item in recommendations:

        skill = item["skill"]
        importance = float(item.get("importance", 0))
        demand = float(item.get("market_demand", 0))

        priority = calculate_priority(
            importance,
            demand
        )

        learning = LEARNING_MAP.get(
            skill.lower(),
            {
                "duration_weeks": 2,
                "topics": [
                    f"Learn {skill} fundamentals",
                    f"Practice {skill}",
                    f"Build a project using {skill}"
                ]
            }
        )

        roadmap.append({
            "skill": skill,
            "importance": importance,
            "market_demand": demand,
            "priority": priority,
            "duration_weeks": learning["duration_weeks"],
            "topics": learning["topics"]
        })

    # Highest priority first
    roadmap.sort(
        key=lambda x: x["priority"],
        reverse=True
    )

    return {
        "total_skill_gaps": len(roadmap),
        "roadmap": roadmap
    }
