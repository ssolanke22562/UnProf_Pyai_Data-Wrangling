# Custom Student Marks Analysis Report

Generated Report File: `custom_summary_report.md`

---

## 1. Subject-Wise Metrics (groupby 'subject')

| subject   |   Average_Mark |   Minimum_Mark |   Maximum_Mark |   Total_Students |
|-----------|----------------|----------------|----------------|------------------|
| Math      |          83.75 |             78 |             92 |                6 |
| Science   |          86    |             75 |             92 |                6 |

---

## 2. Class-Wise Metrics (groupby 'class')

| class     |   Average_Mark |   Total_Students |
|-----------|----------------|------------------|
| Class 10A |         83.125 |                6 |
| Class 10B |         86.625 |                6 |

---

## 3. Student-Wise Performance (groupby 'student_id')

|   student_id | name    | class     |   Average_Mark |   Subjects_Taken |
|--------------|---------|-----------|----------------|------------------|
|          101 | Alice   | Class 10A |         87.5   |                2 |
|          102 | Bob     | Class 10A |         79.375 |                2 |
|          103 | Charlie | Class 10B |         90     |                2 |
|          104 | David   | Class 10B |         82     |                2 |
|          105 | Eva     | Class 10A |         82.5   |                2 |
|          106 | Frank   | Class 10B |         87.875 |                2 |

---

## Technical Details: Pandas Custom Cleaning Applied
* Cleaned Missing Marks using user-selected choices.
* Merged Datasets on common key: `student_id`.
* Dynamic summaries processed using `groupby()`.
