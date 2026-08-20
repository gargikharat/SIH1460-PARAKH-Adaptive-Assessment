# SIH1460 PARAKH - Database Documentation

## 1. Overview

The system uses SQLite as the database for the MVP.

SQLite is used because it is lightweight, easy to configure, and suitable for the hackathon prototype.

The database is responsible for storing:

- Student information
- Teacher information
- Questions
- Assessment attempts
- Student answers
- Topic-wise skill scores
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

The Users table stores student and teacher account information.

### Fields

| Field | Type | Description |
|---|---|---|
| id | INTEGER | Unique user ID |
| username | TEXT | User login name |
| password_hash | TEXT | Hashed password |
| role | TEXT | Student or Teacher |

### Example

id = 1
username = student01
role = student

---

## 4. Questions Table

The Questions table stores all assessment questions.

### Fields

| Field | Type | Description |
|---|---|---|
| id | TEXT | Unique question ID |
| subject | TEXT | Subject name |
| topic | TEXT | Topic name |
| difficulty_level | INTEGER | Difficulty from 1 to 5 |
| question | TEXT | Question text |
| options | TEXT | Available answer options |
| correct_option | TEXT | Correct answer |

### Difficulty Levels

Level 1 → Very Easy
Level 2 → Easy
Level 3 → Medium
Level 4 → Hard
Level 5 → Very Hard

### Example

ID: Q101
Subject: Data Structures
Topic: Arrays
Difficulty: 1

The current question dataset is maintained in:

data/questions.json

---

## 5. Assessment Table

The Assessment table stores information about each assessment attempt.

### Fields

| Field | Type | Description |
|---|---|---|
| id | INTEGER | Unique assessment ID |
| student_id | INTEGER | Student ID |
| subject | TEXT | Selected subject |
| start_time | TEXT | Assessment start time |
| end_time | TEXT | Assessment end time |
| score | REAL | Final assessment score |

### Example

Assessment ID: 101
Student ID: 1
Subject: Data Structures
Score: 78

---

## 6. Answers Table

The Answers table stores the answers submitted by students.

### Fields

| Field | Type | Description |
|---|---|---|
| id | INTEGER | Unique answer ID |
| assessment_id | INTEGER | Related assessment |
| question_id | TEXT | Related question |
| selected_option | TEXT | Student's selected answer |
| correct | INTEGER | 1 for correct, 0 for wrong |
| difficulty_level | INTEGER | Difficulty of the question |
| answered_at | TEXT | Answer timestamp |

### Example

Question: Q103
Selected Answer: O(n)
Correct: 1
Difficulty: 3

---

## 7. Skill Scores Table

The Skill Scores table stores topic-wise student performance.

### Fields

| Field | Type | Description |
|---|---|---|
| id | INTEGER | Unique skill record ID |
| student_id | INTEGER | Student ID |
| topic | TEXT | Topic name |
| skill_score | REAL | Skill score from 0 to 100 |
| updated_at | TEXT | Last update time |

### Example

Student: 1

Arrays → 80
Trees → 60
Graphs → 20

---

## 8. Recommendations Table

The Recommendations table stores remedial learning recommendations for weak topics.

### Fields

| Field | Type | Description |
|---|---|---|
| id | INTEGER | Recommendation ID |
| topic | TEXT | Weak topic |
| title | TEXT | Recommendation title |
| description | TEXT | Learning recommendation |
| resource_type | TEXT | Practice, Notes, Video, etc. |

### Example

Topic: Graphs
Recommendation: Graph Basics
Type: Practice

---

## 9. Topics

Topics are associated with questions and student skill tracking.

### Data Structures

Data Structures
|
+-- Arrays
+-- Linked Lists
+-- Trees
+-- Graphs
+-- Advanced Trees

### Database Systems

Database Systems
|
+-- SQL Basics
+-- Normalization
+-- Transactions
+-- Indexing
+-- Concurrency Control

### Computer Networks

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

### Student Skills

Users
  |
  | 1
  |
  | N
  v
Skill Scores

### Recommendations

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

Correct Answer → +10
Wrong Answer → -10

The score is limited between 0 and 100.

### Example

Initial = 50

Correct → 60
Correct → 70
Wrong → 60

---

## 13. Learner Detection

Topic-wise skill scores are used to identify weak learning areas.

Skill Score:

0–39
↓
Needs Remedial Support

40–69
↓
Developing

70–100
↓
Proficient

### Example

Graphs → 20
         ↓
Needs Remedial Support

The system can then provide targeted recommendations for the weak topic.

---

## 14. Assessment Data Flow

Question
   |
   v
Student Answer
   |
   v
Answer Evaluation
   |
   v
Answer Stored
   |
   v
Skill Score Updated
   |
   v
Performance Analyzed
   |
   +----------------------+
   |                      |
   v                      v
Next Question       Weak Topic Detection
                          |
                          v
                    Recommendation

---

## 15. Data Privacy

The system should protect student information.

Important practices:

- Store password hashes instead of plain passwords.
- Do not expose correct answers before answer submission.
- Validate API requests.
- Restrict teacher analytics to authorized teachers.
- Store only required student information.
- Avoid storing unnecessary sensitive personal information.

---

## 16. Why SQLite?

SQLite is suitable for the MVP because:

- No separate database server is required.
- Easy to configure.
- Lightweight.
- Works well with Python.
- Easy to backup.
- Suitable for a hackathon prototype.
- Requires minimal setup.

For a larger production system, SQLite can later be migrated to PostgreSQL or another scalable database.

---

## 17. Current Project Database Structure

Database
|
+-- Users
|    +-- Students
|    +-- Teachers
|
+-- Questions
|    +-- Subjects
|    +-- Topics
|    +-- Difficulty Levels
|
+-- Assessments
|    +-- Student Attempts
|    +-- Scores
|
+-- Answers
|    +-- Selected Answers
|    +-- Correctness
|
+-- Skill Scores
|    +-- Topic Performance
|
+-- Recommendations
     +-- Remedial Learning

---

## 18. Future Database Improvements

Future versions can include:

- PostgreSQL migration
- Detailed student progress history
- Learning resource tracking
- Recommendation feedback
- Teacher intervention records
- Personalized learning paths
- Historical performance analytics
- Machine Learning prediction results
- Long-term student progress tracking