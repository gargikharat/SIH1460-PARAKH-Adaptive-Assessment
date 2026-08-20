class SkillTracker:
    """
    Tracks student skill scores topic-wise.

    Skill score range: 0 to 100.
    Initial score: 50.
    """

    def __init__(self, initial_score=50):
        self.initial_score = initial_score
        self.skills = {}

    def initialize_topic(self, topic):
        """Initialize a topic if it does not exist."""

        if topic not in self.skills:
            self.skills[topic] = self.initial_score

    def get_skill(self, topic):
        """Return the current skill score of a topic."""

        self.initialize_topic(topic)

        return self.skills[topic]

    def update_skill(self, topic, correct):
        """
        Update skill after an answer.

        Correct answer: +10
        Wrong answer:   -10
        """

        self.initialize_topic(topic)

        if correct:
            self.skills[topic] += 10
        else:
            self.skills[topic] -= 10

        # Keep score between 0 and 100
        self.skills[topic] = max(
            0,
            min(100, self.skills[topic])
        )

        return self.skills[topic]

    def get_all_skills(self):
        """Return all topic-wise skill scores."""

        return self.skills.copy()

    def get_weakest_topic(self):
        """Return the topic with the lowest skill score."""

        if not self.skills:
            return None

        return min(
            self.skills,
            key=self.skills.get
        )

    def get_strongest_topic(self):
        """Return the topic with the highest skill score."""

        if not self.skills:
            return None

        return max(
            self.skills,
            key=self.skills.get
        )