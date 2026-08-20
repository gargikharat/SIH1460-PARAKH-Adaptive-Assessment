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

Correct Answer -> Increase Difficulty by 1

Wrong Answer -> Decrease Difficulty by 1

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
Wrong Answer -> -10

The skill score is maintained between 0 and 100.

Example:

Initial Skill = 50
Correct -> 60
Correct -> 70
Wrong -> 60

---

## 5. Learner Detection

The system classifies student performance using topic-wise skill scores.

0-39 -> Needs Remedial Support
40-69 -> Developing
70-100 -> Proficient

Example:

Arrays -> 80 -> Proficient
Trees -> 60 -> Developing
Graphs -> 20 -> Needs Remedial Support

A topic below 40 is identified as a weak area requiring remedial support.

---

## 6. Question Selection

The Question Selector selects the next question using:

- Subject
- Difficulty Level
- Previously answered questions

The system first searches for an unanswered question matching the required subject and difficulty.

If an exact difficulty question is not available, the system selects the nearest available difficulty level.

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
- Calculate next difficulty level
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
- Match required difficulty
- Avoid previously answered questions
- Select nearest available difficulty when necessary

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
- Provide topic-specific recommendations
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

Arrays -> 80
Linked Lists -> 70
Trees -> 60
Graphs -> 20

Weak Topic: Graphs
Skill Score: 20
Status: Needs Remedial Support

Recommendations:

- Graph Basics
- BFS and DFS
- Shortest Path Algorithms
- Graph Practice Questions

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

The assessment dataset contains:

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

The Adaptive Engine has been tested successfully.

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

The main goal is to move from a one-size-fits-all assessment model to a personalized assessment model.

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

The system provides a personalized and data-driven approach to student assessment and remedial learning.
'@ | Set-Content docs\architecture.md

@'
# SIH1460 PARAKH - API Documentation

## 1. Overview

The backend API connects the React frontend with the Adaptive Assessment Engine and SQLite database.

The API is responsible for:

- Student authentication
- Subject and question retrieval
- Answer submission
- Adaptive difficulty calculation
- Skill tracking
- Assessment results
- Personalized recommendations
- Teacher analytics

---

## 2. API Architecture

React Frontend
      |
      v
FastAPI
      |
      +------------------+
      |                  |
      v                  v
Adaptive Engine       SQLite
      |
      v
Next Question

---

## 3. Authentication API

### POST /login

Used to authenticate a student or teacher.

### Request

{
  "username": "student01",
  "password": "password123"
}

### Response

{
  "user_id": 1,
  "username": "student01",
  "role": "student"
}

---

## 4. Get Questions

### GET /questions

Returns questions available for the selected subject.

Example:

GET /questions?subject=Data%20Structures

The response contains:

- Question ID
- Subject
- Topic
- Difficulty Level
- Question
- Options

The correct answer should not be exposed to the frontend during the assessment.

---

## 5. Submit Answer

### POST /submit-answer

This is the main endpoint for the adaptive assessment.

### Request

{
  "student_id": 1,
  "question_id": "Q103",
  "selected_option": "O(n)"
}

### Backend Processing

Student Answer
      |
      v
Find Question
      |
      v
Check Correct Answer
      |
      v
Update Skill Score
      |
      v
Adaptive Engine
      |
      v
Calculate Next Difficulty
      |
      v
Select Next Question

### Response

{
  "correct": true,
  "skill_score": 60,
  "current_difficulty": 3,
  "next_difficulty": 4,
  "next_question": {
    "id": "Q104",
    "subject": "Data Structures",
    "topic": "Graphs",
    "difficulty_level": 4
  }
}

---

## 6. Get Assessment Results

### GET /results/{student_id}

Returns the student's assessment performance.

Example response:

{
  "student_id": 1,
  "overall_score": 78,
  "topic_performance": {
    "Arrays": 80,
    "Trees": 70,
    "Graphs": 35
  },
  "weak_topics": [
    "Graphs"
  ]
}

---

## 7. Get Recommendations

### GET /recommendations/{student_id}

Returns personalized remedial recommendations.

Example response:

{
  "weak_topic": "Graphs",
  "recommendations": [
    "Graph Basics",
    "BFS and DFS",
    "Shortest Path Algorithms",
    "Graph Practice Questions"
  ]
}

---

## 8. Teacher Analytics

### GET /teacher/analytics

Returns overall student performance for the teacher dashboard.

Example response:

{
  "total_students": 120,
  "average_score": 72,
  "strongest_topic": "Arrays",
  "weakest_topic": "Graphs",
  "students_needing_help": 23
}

---

## 9. API to Adaptive Engine Flow

POST /submit-answer
        |
        v
Answer Evaluation
        |
        v
AdaptiveEngine
        |
        +----> SkillTracker
        |
        +----> Difficulty Calculation
        |
        +----> QuestionSelector
        |
        +----> LearnerDetector
        |
        +----> RecommendationEngine
        |
        v
API Response
        |
        v
React Frontend

---

## 10. Difficulty Levels

Level 1 -> Very Easy
Level 2 -> Easy
Level 3 -> Medium
Level 4 -> Hard
Level 5 -> Very Hard

Correct Answer -> Difficulty + 1
Wrong Answer -> Difficulty - 1

The difficulty is always limited between Level 1 and Level 5.

---

## 11. Skill Score

Each topic has a skill score from 0 to 100.

Initial Score = 50

Correct Answer -> +10
Wrong Answer -> -10

Learner Classification:

0-39 -> Needs Remedial Support
40-69 -> Developing
70-100 -> Proficient

---

## 12. Error Handling

The API should return appropriate errors when:

- Student does not exist
- Question does not exist
- Invalid answer is submitted
- Invalid subject is requested
- Assessment session does not exist

Example:

{
  "detail": "Question not found"
}

---

## 13. Security Notes

- Passwords should never be stored as plain text.
- Correct answers should not be exposed before answer submission.
- Student data should only be accessible to authorized users.
- Teacher analytics should require teacher authorization.
- API input should be validated before processing.

---

## 14. Future API Extensions

Future versions may include:

- Student progress API
- Learning path API
- ML-based prediction API
- IRT-based assessment API
- Teacher alerts
- Advanced analytics
- Recommendation feedback API
'@ | Set-Content docs\api.md

@'
# SIH1460 PARAKH - Database Documentation

## 1. Overview

The system uses SQLite as the database for the MVP.

SQLite is selected because it is lightweight, easy to configure and suitable for a 2-day hackathon prototype.

The database stores:

- Student information
- Teacher information
- Questions
- Assessment attempts
- Student answers
- Topic-wise skills
- Assessment results
- Recommendations

---

## 2. Database Architecture

SQLite Database
       |
       +---------------+---------------+
       |               |               |
       v               v               v
    Users          Questions      Assessments
       |               |               |
       |               |               v
       |               |            Answers
       |               |               |
       |               |               v
       |               |          Skill Scores
       |               |               |
       |               |               v
       |               |       Recommendations
       |               |
       v               v
    Students         Topics

---

## 3. Users Table

Stores student and teacher login information.

Fields:

- id - INTEGER - Unique user ID
- username - TEXT - User login name
- password_hash - TEXT - Hashed password
- role - TEXT - Student or teacher

Example:

id = 1
username = student01
role = student

---

## 4. Questions Table

Stores assessment questions.

Fields:

- id - TEXT - Unique question ID
- subject - TEXT - Subject name
- topic - TEXT - Topic name
- difficulty_level - INTEGER - Difficulty from 1 to 5
- question - TEXT - Question text
- options - TEXT - Question options
- correct_option - TEXT - Correct answer

Difficulty Levels:

1 -> Very Easy
2 -> Easy
3 -> Medium
4 -> Hard
5 -> Very Hard

Example:

ID: Q101
Subject: Data Structures
Topic: Arrays
Difficulty: 1

The current question dataset is maintained in:

data/questions.json

---

## 5. Assessment Table

Stores information about an assessment attempt.

Fields:

- id - INTEGER - Assessment ID
- student_id - INTEGER - Student who took the assessment
- subject - TEXT - Selected subject
- start_time - TEXT - Assessment start time
- end_time - TEXT - Assessment end time
- score - REAL - Final score

Example:

Assessment ID: 101
Student ID: 1
Subject: Data Structures
Score: 78

---

## 6. Answers Table

Stores individual answers given by students.

Fields:

- id - INTEGER - Answer ID
- assessment_id - INTEGER - Related assessment
- question_id - TEXT - Question ID
- selected_option - TEXT - Student's answer
- correct - INTEGER - 1 for correct, 0 for wrong
- difficulty_level - INTEGER - Difficulty of question
- answered_at - TEXT - Answer timestamp

Example:

Question: Q103
Selected: O(n)
Correct: 1
Difficulty: 3

---

## 7. Skill Scores Table

Stores topic-wise student skill.

Fields:

- id - INTEGER - Skill record ID
- student_id - INTEGER - Student ID
- topic - TEXT - Topic name
- skill_score - REAL - Skill score from 0 to 100
- updated_at - TEXT - Last update time

Example:

Student: 1

Arrays -> 80
Trees -> 60
Graphs -> 20

---

## 8. Recommendations Table

Stores remedial recommendations for weak topics.

Fields:

- id - INTEGER - Recommendation ID
- topic - TEXT - Weak topic
- title - TEXT - Recommendation title
- description - TEXT - Learning recommendation
- resource_type - TEXT - Video, notes, practice, etc.

Example:

Topic: Graphs
Recommendation: Graph Basics
Type: Practice

---

## 9. Topics

Topics are associated with questions and student skill tracking.

Example:

Data Structures
|
+-- Arrays
+-- Linked Lists
+-- Trees
+-- Graphs
+-- Advanced Trees

Database Systems
|
+-- SQL Basics
+-- Normalization
+-- Transactions
+-- Indexing
+-- Concurrency Control

Computer Networks
|
+-- OSI Model
+-- Transport Protocols
+-- Subnetting
+-- Application Protocols
+-- Congestion Control

---

## 10. Database Relationships

Users
  |
  | 1
  |
  | N
  v
Assessments
  |
  | 1
  |
  | N
  v
Answers
  |
  | N
  |
  | 1
  v
Questions

Student Skills:

Users
  |
  | 1
  |
  | N
  v
Skill Scores

Recommendations:

Topics
  |
  | 1
  |
  | N
  v
Recommendations

---

## 11. Adaptive Assessment Data Flow

Student
   |
   v
Answer Question
   |
   v
Save Answer
   |
   v
Check Correctness
   |
   v
Update Skill Score
   |
   v
Calculate Next Difficulty
   |
   v
Select Next Question
   |
   v
Save Updated Skill

---

## 12. Skill Score Logic

Each topic starts with a skill score of 50.

Correct Answer -> +10
Wrong Answer -> -10

The score is restricted to:

0 <= Skill Score <= 100

Example:

Initial = 50
Correct -> 60
Correct -> 70
Wrong -> 60

---

## 13. Learner Detection

The database stores topic-wise skill scores so that the system can identify weak learning areas.

Skill Score:

0-39
  |
  v
Needs Remedial Support

40-69
  |
  v
Developing

70-100
  |
  v
Proficient

Example:

Graphs -> 20
        |
        v
Needs Remedial Support

---

## 14. Data Privacy

The system should protect student information.

Important practices:

- Store password hashes instead of plain passwords.
- Do not expose correct answers to students before submission.
- Validate API requests.
- Restrict teacher analytics to authorized teachers.
- Store only required student information.
- Avoid storing sensitive personal information unnecessarily.

---

## 15. SQLite for MVP

SQLite is suitable for the hackathon because:

- No separate database server is required.
- Easy to configure.
- Lightweight.
- Works well with Python.
- Simple backup and deployment.
- Suitable for a prototype.

For a larger production system, the database can later be migrated to PostgreSQL or another scalable database.

---

## 16. Future Database Improvements

Future versions can include:

- PostgreSQL migration
- More detailed student progress history
- Learning resource tracking
- Recommendation feedback
- Teacher intervention records
- Student learning paths
- Historical performance analytics
- ML model prediction results
'@ | Set-Content docs\database.md

git add docs
git commit -m "Complete project documentation"
git push origin feature/dashboard
git status