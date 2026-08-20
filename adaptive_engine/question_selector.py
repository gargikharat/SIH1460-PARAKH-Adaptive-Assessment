class QuestionSelector:
    """
    Selects questions based on subject,
    difficulty level and previously answered questions.
    """

    def __init__(self, questions):
        self.questions = questions

    def get_subject_questions(self, subject):
        """Return all questions for a subject."""

        return [
            question
            for question in self.questions
            if question.get("subject", "").lower()
            == subject.lower()
        ]

    def get_available_questions(
        self,
        subject,
        difficulty_level,
        answered_ids=None
    ):
        """Return unanswered questions matching the level."""

        if answered_ids is None:
            answered_ids = set()

        return [
            question
            for question in self.questions
            if question.get("subject", "").lower()
            == subject.lower()
            and question.get("difficulty_level")
            == difficulty_level
            and question.get("id") not in answered_ids
        ]

    def select_question(
        self,
        subject,
        difficulty_level,
        answered_ids=None
    ):
        """
        Select the best available question.

        Priority:
        1. Exact difficulty
        2. Nearest difficulty
        3. Any unanswered question
        """

        if answered_ids is None:
            answered_ids = set()

        # --------------------------------
        # 1. Exact difficulty
        # --------------------------------

        exact_questions = self.get_available_questions(
            subject,
            difficulty_level,
            answered_ids
        )

        if exact_questions:
            return exact_questions[0]

        # --------------------------------
        # 2. Find nearest difficulty
        # --------------------------------

        subject_questions = [
            question
            for question in self.questions
            if question.get("subject", "").lower()
            == subject.lower()
            and question.get("id") not in answered_ids
        ]

        if subject_questions:

            nearest_question = min(
                subject_questions,
                key=lambda question:
                    abs(
                        question.get("difficulty_level", 3)
                        - difficulty_level
                    )
            )

            return nearest_question

        # --------------------------------
        # 3. No questions left
        # --------------------------------

        return None