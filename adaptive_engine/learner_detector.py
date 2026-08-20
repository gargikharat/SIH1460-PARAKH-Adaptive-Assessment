class LearnerDetector:
    """
    Identifies learner performance level
    using topic-wise skill scores.
    """

    REMEDIAL_THRESHOLD = 40
    DEVELOPING_THRESHOLD = 70

    def classify_topic(self, skill_score):
        """
        Classify a topic based on skill score.
        """

        if skill_score < self.REMEDIAL_THRESHOLD:
            return "Needs Remedial Support"

        if skill_score < self.DEVELOPING_THRESHOLD:
            return "Developing"

        return "Proficient"

    def get_weak_topics(self, skills):
        """
        Return topics requiring remedial support.
        """

        return {
            topic: score
            for topic, score in skills.items()
            if score < self.REMEDIAL_THRESHOLD
        }

    def get_developing_topics(self, skills):
        """
        Return topics where the student is developing.
        """

        return {
            topic: score
            for topic, score in skills.items()
            if self.REMEDIAL_THRESHOLD <= score < self.DEVELOPING_THRESHOLD
        }

    def analyze(self, skills):
        """
        Generate complete learner analysis.
        """

        classifications = {
            topic: self.classify_topic(score)
            for topic, score in skills.items()
        }

        weak_topics = self.get_weak_topics(skills)

        developing_topics = self.get_developing_topics(skills)

        return {
            "classifications": classifications,
            "weak_topics": weak_topics,
            "developing_topics": developing_topics,
            "needs_remedial_support":
                len(weak_topics) > 0
        }