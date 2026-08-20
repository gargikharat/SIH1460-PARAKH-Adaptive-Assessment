from .skill_tracker import SkillTracker


class AdaptiveEngine:
    """
    Rule-based adaptive assessment engine.

    Difficulty levels:
        1 = Very Easy
        2 = Easy
        3 = Medium
        4 = Hard
        5 = Very Hard
    """

    MIN_DIFFICULTY = 1
    MAX_DIFFICULTY = 5

    def __init__(self):
        self.skill_tracker = SkillTracker()

    def calculate_next_difficulty(
        self,
        current_difficulty,
        correct
    ):
        """
        Increase difficulty after a correct answer.
        Decrease difficulty after a wrong answer.
        """

        if correct:
            next_difficulty = current_difficulty + 1
        else:
            next_difficulty = current_difficulty - 1

        # Keep difficulty between 1 and 5
        next_difficulty = max(
            self.MIN_DIFFICULTY,
            min(
                self.MAX_DIFFICULTY,
                next_difficulty
            )
        )

        return next_difficulty

    def process_answer(
        self,
        topic,
        current_difficulty,
        correct
    ):
        """
        Process a student's answer.

        Returns:
            skill score
            next difficulty
        """

        new_skill = self.skill_tracker.update_skill(
            topic,
            correct
        )

        next_difficulty = self.calculate_next_difficulty(
            current_difficulty,
            correct
        )

        return {
            "topic": topic,
            "correct": correct,
            "skill_score": new_skill,
            "current_difficulty": current_difficulty,
            "next_difficulty": next_difficulty
        }

    def get_skill_analysis(self):
        """Return complete student skill analysis."""

        skills = self.skill_tracker.get_all_skills()

        return {
            "skills": skills,
            "strongest_topic":
                self.skill_tracker.get_strongest_topic(),
            "weakest_topic":
                self.skill_tracker.get_weakest_topic()
        }