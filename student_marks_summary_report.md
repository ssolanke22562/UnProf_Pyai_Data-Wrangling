# Student Marks Analysis Summary Report

Generated on: 2026-06-27

This report summarizes the student academic performance dataset. The original data contained missing values which were cleaned using pandas.

---

## 1. Subject-Wise Performance

Below is the summary of marks obtained in each subject:

| Subject   |   Average Mark |   Minimum Mark |   Maximum Mark |   Total Students |
|-----------|----------------|----------------|----------------|------------------|
| Math      |        55.8333 |              0 |             92 |                6 |
| Science   |        71.6667 |              0 |             92 |                6 |

---

## 2. Class-Wise Performance

Below is the average performance comparison between different classes:

| Class     |   Average Mark |
|-----------|----------------|
| Class 10A |        69.1667 |
| Class 10B |        58.3333 |

---

## 3. Individual Student Performance Summary

Below is the summary of each student's average score across all subjects:

|   Student ID | Name    | Class     |   Average Mark |
|--------------|---------|-----------|----------------|
|          101 | Alice   | Class 10A |           87.5 |
|          102 | Bob     | Class 10A |           37.5 |
|          103 | Charlie | Class 10B |           90   |
|          104 | David   | Class 10B |           39   |
|          105 | Eva     | Class 10A |           82.5 |
|          106 | Frank   | Class 10B |           46   |

---

## Technical Details: Pandas Concepts Applied
- **DataFrame**: Used to represent the tabular dataset of students and marks.
- **read_csv()**: Loaded raw data from `students.csv` and `marks.csv` with automated missing value identifier (`na_values=['N/A']`).
- **fillna()**: Handled missing exam entries (NaNs) by filling them with `0`.
- **merge()**: Combined student profile attributes with their score entries on the `student_id` key.
- **groupby()**: Aggregated performance metrics across different groups (`subject`, `class`, and individual `student`).
