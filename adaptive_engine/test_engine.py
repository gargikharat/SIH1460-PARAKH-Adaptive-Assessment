from .adaptive_engine import AdaptiveEngine
from .question_selector import QuestionSelector
from .learner_detector import LearnerDetector
from .recommendation import RecommendationEngine

import json
from pathlib import Path


def load_questions():
    project_root = Path(__file__).resolve().parent.parent
    questions_file = project_root / "data" / "questions.json"

    with open(
        questions_file,
        "r",
        encoding="utf-8"
    ) as file:
        return json.load(file)


def main():

    print("=" * 50)
    print("SIH1460 ADAPTIVE ASSESSMENT ENGINE")
    print("=" * 50)

    # -----------------------------------------
    # Load Questions
    # -----------------------------------------

    questions = load_questions()

    print(f"\nTotal Questions: {len(questions)}")

    # -----------------------------------------
    # Create Engine
    # -----------------------------------------

    engine = AdaptiveEngine()

    # -----------------------------------------
    # Initial Question
    # -----------------------------------------

    current_difficulty = 3

    print(
        f"\nInitial Difficulty: "
        f"{current_difficulty}"
    )

    # -----------------------------------------
    # Student answers correctly
    # -----------------------------------------

    result = engine.process_answer(
        topic="Trees",
        current_difficulty=current_difficulty,
        correct=True
    )

    print("\nAfter Correct Answer:")
    print(result)

    current_difficulty = result[
        "next_difficulty"
    ]

    # -----------------------------------------
    # Student answers correctly again
    # -----------------------------------------

    result = engine.process_answer(
        topic="Trees",
        current_difficulty=current_difficulty,
        correct=True
    )

    print("\nAfter Second Correct Answer:")
    print(result)

    current_difficulty = result[
        "next_difficulty"
    ]

    # -----------------------------------------
    # Student gets hard question wrong
    # -----------------------------------------

    result = engine.process_answer(
        topic="Trees",
        current_difficulty=current_difficulty,
        correct=False
    )

    print("\nAfter Wrong Answer:")
    print(result)

    # -----------------------------------------
    # Show Skills
    # -----------------------------------------

    analysis = engine.get_skill_analysis()

    print("\nTopic Skills:")
    print(analysis)

    # -----------------------------------------
    # Question Selection
    # -----------------------------------------

    selector = QuestionSelector(
        questions
    )

    question = selector.select_question(
        subject="Data Structures",
        difficulty_level=current_difficulty,
        answered_ids=set()
    )

    print("\nNext Question:")
    print(question)

    # -----------------------------------------
    # Create a weak topic for testing
    # -----------------------------------------

    engine.process_answer(
        topic="Graphs",
        current_difficulty=3,
        correct=False
    )

    engine.process_answer(
        topic="Graphs",
        current_difficulty=2,
        correct=False
    )

    engine.process_answer(
        topic="Graphs",
        current_difficulty=1,
        correct=False
    )

    # -----------------------------------------
    # Learner Detection
    # -----------------------------------------

    skills = engine.skill_tracker.get_all_skills()

    detector = LearnerDetector()

    learner_analysis = detector.analyze(
        skills
    )

    print("\nLearner Analysis:")
    print(learner_analysis)

    # -----------------------------------------
    # Recommendations
    # -----------------------------------------

    recommendation_engine = (
        RecommendationEngine()
    )

    recommendations = (
        recommendation_engine.get_recommendations(
            learner_analysis["weak_topics"]
        )
    )

    print("\nRecommendations:")

    for topic, items in recommendations.items():

        print(f"\n{topic}:")

        for item in items:

            print(f"  -> {item}")


if __name__ == "__main__":
    main()