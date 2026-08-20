class RecommendationEngine:
    """
    Generates personalized remedial recommendations
    based on weak topics.
    """

    def __init__(self):

        self.recommendations = {

            "Arrays": [
                "Array Basics",
                "Array Operations",
                "Time Complexity of Arrays",
                "Practice Questions on Arrays"
            ],

            "Linked Lists": [
                "Linked List Basics",
                "Insertion and Deletion",
                "Linked List Traversal",
                "Practice Questions on Linked Lists"
            ],

            "Trees": [
                "Tree Basics",
                "Binary Trees",
                "Binary Search Trees",
                "Practice Questions on Trees"
            ],

            "Graphs": [
                "Graph Basics",
                "BFS and DFS",
                "Shortest Path Algorithms",
                "Practice Questions on Graphs"
            ],

            "Advanced Trees": [
                "AVL Trees",
                "Tree Balancing",
                "AVL Rotations",
                "Practice Questions on Advanced Trees"
            ],

            "SQL Basics": [
                "SQL Basics",
                "SELECT and WHERE",
                "SQL Queries Practice",
                "Practice Questions on SQL"
            ],

            "Normalization": [
                "Normalization Basics",
                "1NF, 2NF and 3NF",
                "Functional Dependencies",
                "Practice Questions on Normalization"
            ],

            "Transactions": [
                "Transaction Basics",
                "ACID Properties",
                "Transaction States",
                "Practice Questions on Transactions"
            ],

            "Indexing": [
                "Database Indexing Basics",
                "B+ Tree Index",
                "Index Selection",
                "Practice Questions on Indexing"
            ],

            "Concurrency Control": [
                "Concurrency Control Basics",
                "Locking",
                "Deadlocks",
                "Practice Questions on Concurrency"
            ],

            "OSI Model": [
                "OSI Model Basics",
                "OSI Layers",
                "Network Layer",
                "Practice Questions on OSI"
            ],

            "Transport Protocols": [
                "TCP and UDP Basics",
                "TCP Connection",
                "Reliable Data Transfer",
                "Practice Questions on TCP"
            ],

            "Subnetting": [
                "Subnetting Basics",
                "CIDR Notation",
                "Subnet Calculations",
                "Practice Questions on Subnetting"
            ],

            "Application Protocols": [
                "Application Layer Basics",
                "DNS",
                "HTTP and HTTPS",
                "Practice Questions on Protocols"
            ],

            "Congestion Control": [
                "TCP Congestion Control",
                "Slow Start",
                "Congestion Avoidance",
                "Practice Questions on Congestion Control"
            ]
        }

    def get_recommendations(self, weak_topics):
        """
        Return recommendations for weak topics.
        """

        result = {}

        for topic in weak_topics:

            result[topic] = self.recommendations.get(
                topic,
                [
                    f"{topic} Basics",
                    f"{topic} Fundamentals",
                    f"{topic} Practice Questions"
                ]
            )

        return result

    def get_topic_recommendations(self, topic):
        """
        Return recommendations for one topic.
        """

        return self.recommendations.get(
            topic,
            [
                f"{topic} Basics",
                f"{topic} Fundamentals",
                f"{topic} Practice Questions"
            ]
        )