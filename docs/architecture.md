@'
# SIH1460 PARAKH - Adaptive Assessment Architecture

## 1. Overview

SIH1460 PARAKH is an Adaptive Assessment system that dynamically changes the difficulty of the next question based on a student's previous performance.

Instead of giving every student the same questions, the system analyzes their answers and continuously selects questions according to their demonstrated skill level.

The main goal is to identify weak learners and weak learning areas and provide personalized remedial recommendations.

---

## 2. Overall System Flow

Student
   |
   v
Login / Subject Selection
   |
   v
Start Assessment
   |
   v
Question Selection
   |
   v
Student Answers
   |
   v
Answer Evaluation
   |
   v
Adaptive Engine
   |
   +----------------------+
   |                      |
   v                      v
Skill Tracking      Difficulty Update
   |                      |
   +----------+-----------+
              |
              v
        Next Question
              |
              v
       Weak Topic Detection
              |
              v
      Remedial Recommendation
              |
              v
       Student Dashboard
              |
              v
       Teacher Analytics

---

## 3. Adaptive Engine

The Adaptive Engine is the core intelligence of the assessment system.

It dynamically changes the difficulty of the next question based on whether the student answered the previous question correctly or incorrectly.

### Adaptive Rule

Correct Answer
      |
      v
Increase Difficulty by 1

Wrong Answer
      |
      v
Decrease Difficulty by 1

Difficulty levels:

Level 1 -> Very Easy
Level 2 -> Easy
Level 3 -> Medium
Level 4 -> Hard
Level 5 -> Very Hard

The difficulty level is always maintained between Level 1 and Level 5.

### Example

Level 3
   |
Correct
   v
Level 4
   |
Correct
   v
Level 5
   |
Wrong
   v
Level 4

---

## 4. Skill Tracking

The system maintains a separate skill score for each topic.

Initial skill score = 50

Correct Answer -> +10
Wrong Answer   -> -10

The skill score is always maintained between 0 and 100.

Example:

Initial Skill = 50
Correct -> 60
Correct -> 70
Wrong   -> 60

This allows the system to understand the student's performance in different topics.

---

## 5. Learner Detection

The system classifies student performance using topic-wise skill scores.

0-39    -> Needs Remedial Support
40-69   -> Developing
70-100  -> Proficient

Example:

Arrays        -> 80 -> Proficient
Trees         -> 60 -> Developing
Graphs        -> 20 -> Needs Remedial Support

If a topic has a skill score below 40, the system identifies it as a weak area requiring remedial support.

---

## 6. Question Selection

The Question Selector selects the next question using:

- Subject
- Difficulty Level
- Previously answered questions

The system first searches for an unanswered question matching the required subject and difficulty.

If an exact difficulty question is not available, the system selects the nearest available difficulty level.

This prevents the assessment from stopping when a particular difficulty level has no available question.

---

## 7. Remedial Recommendation

When a weak topic is detected, the Recommendation Engine provides targeted learning resources and practice activities.

Example:

Weak Topic: Graphs

Recommendations:

- Graph Basics
- BFS and DFS
- Shortest Path Algorithms
- Graph Practice Questions

The purpose is to help students improve their weak areas through targeted learning and practice.

---

## 8. Adaptive Engine Modules

### adaptive_engine.py

Main adaptive assessment controller.

Responsibilities:

- Process student answers
- Calculate the next difficulty level
- Update student performance
- Connect skill tracking with question selection

### skill_tracker.py

Maintains topic-wise student skill scores.

Responsibilities:

- Initialize skill scores
- Increase skill after correct answers
- Decrease skill after wrong answers
- Find strongest topics
- Find weakest topics

### question_selector.py

Selects the next appropriate question.

Responsibilities:

- Filter questions by subject
- Match the required difficulty level
- Avoid previously answered questions
- Select the nearest available difficulty when necessary

### learner_detector.py

Identifies weak topics and students requiring additional support.

Responsibilities:

- Classify topic performance
- Detect weak topics
- Identify remedial requirements
- Classify students as proficient, developing, or needing remedial support

### recommendation.py

Generates personalized remedial recommendations.

Responsibilities:

- Identify learning resources for weak topics
- Provide topic-specific learning recommendations
- Provide practice activities

---

## 9. Data Flow

Question
   |
   v
Student Answer
   |
   v
Correct / Wrong
   |
   v
Skill Tracker
   |
   v
Updated Skill Score
   |
   v
Adaptive Engine
   |
   v
Next Difficulty Level
   |
   v
Question Selector
   |
   v
Next Question

At the same time:

Updated Skill Score
        |
        v
Learner Detector
        |
        v
Weak Topic
        |
        v
Recommendation Engine
        |
        v
Remedial Learning Content

---

## 10. Example Adaptive Assessment

A student starts with a Level 3 question.

Question 1
Difficulty: Level 3
Answer: Correct
        |
        v
Next Difficulty: Level 4

Question 2
Difficulty: Level 4
Answer: Correct
        |
        v
Next Difficulty: Level 5

Question 3
Difficulty: Level 5
Answer: Wrong
        |
        v
Next Difficulty: Level 4

The system continuously adapts the assessment according to the student's performance.

---

## 11. Weak Learner Example

Suppose the student's topic-wise performance is:

Arrays        -> 80
Linked Lists  -> 70
Trees         -> 60
Graphs        -> 20

The system identifies:

Weak Topic: Graphs
Skill Score: 20
Status: Needs Remedial Support

The system then provides:

- Graph Basics
- BFS and DFS
- Shortest Path Algorithms
- Graph Practice Questions

This allows the student to focus on the topic where additional learning support is required.

---

## 12. Technology Architecture

Frontend
React.js + Tailwind CSS + Recharts
        |
        v
Backend
Python + FastAPI
        |
        v
Adaptive Engine
Python
        |
        v
Database
SQLite

---

## 13. Current Question Dataset

The current assessment dataset contains questions with the following fields:

- Question ID
- Subject
- Topic
- Difficulty Level
- Question
- Options
- Correct Option

Example:

{
  "id": "Q101",
  "subject": "Data Structures",
  "topic": "Arrays",
  "difficulty_level": 1,
  "question": "What is the time complexity to access an element in an array by index?",
  "options": [
    "O(1)",
    "O(n)",
    "O(log n)",
    "O(n^2)"
  ],
  "correct_option": "O(1)"
}

---

## 14. Current Adaptive Engine Test

The Adaptive Engine has been tested successfully with the current question dataset.

Tested features:

- Question dataset loading
- Correct answer detection
- Difficulty increase
- Difficulty decrease
- Difficulty boundary handling
- Topic-wise skill tracking
- Weak topic detection
- Learner classification
- Next question selection
- Remedial recommendations

Example:

Initial Difficulty: 3

Correct Answer
-> Skill: 60
-> Next Difficulty: 4

Correct Answer
-> Skill: 70
-> Next Difficulty: 5

Wrong Answer
-> Skill: 60
-> Next Difficulty: 4

---

## 15. Relationship to Smart Education

The system supports the Smart Education objective of identifying slow learners and providing remedial teaching.

The system analyzes assessment data to identify students and topics where performance is low.

Assessment Data
       |
       v
Performance Analysis
       |
       v
Skill Estimation
       |
       v
Weak Learner / Weak Topic Detection
       |
       v
Personalized Remedial Recommendation
       |
       v
Targeted Practice

This helps students cope with educational requirements by providing learning support based on their individual performance.

---

## 16. Future Scope

The current MVP uses a rule-based adaptive assessment algorithm.

Future versions can include:

- Machine Learning based skill prediction
- Item Response Theory (IRT)
- Larger question banks
- Personalized learning paths
- Advanced student performance prediction
- Automated teacher alerts
- Detailed learning analytics
- More subjects and topics
- Continuous learner progress tracking

---

## 17. Project Goal

The main goal of the system is to move from a one-size-fits-all assessment model to a personalized assessment model.

Traditional Assessment:

Same Questions
      |
      v
All Students
      |
      v
Same Difficulty

Adaptive Assessment:

Student Performance
      |
      v
Skill Analysis
      |
      v
Personalized Difficulty
      |
      v
Weak Area Detection
      |
      v
Remedial Recommendation

The system therefore provides a more personalized and data-driven approach to student assessment and remedial learning.
'@ | Set-Content docs\architecture.md

git add docs\architecture.md
git commit -m "Add adaptive assessment architecture documentation"
git push origin feature/dashboard
git status