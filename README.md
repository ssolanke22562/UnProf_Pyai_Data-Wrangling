# Interactive Student Marks Analysis Project

This project is a Python-based data analysis tool designed to load, clean, merge, and aggregate student academic performance data using the `pandas` library. It operates via a user-defined, menu-driven command-line dashboard.

It demonstrates the application of five key pandas concepts:
1. **`DataFrame`**
2. **`read_csv()`**
3. **`fillna()`**
4. **`groupby()`**
5. **`merge()`**

---

## Project Structure

- `students.csv`: Contains student profiles (`student_id`, `name`, `class`).
- `marks.csv`: Contains student marks for different subjects, including missing/NaN values.
- `analyzer.py`: The interactive command-line dashboard with a menu-driven program.
- `requirements.txt`: Python dependencies (`pandas` and `tabulate`).
- `custom_summary_report.md`: The generated markdown report summarizing the metrics.

---

## Setup & Running Instructions

1. Ensure you have Python installed (Python 3.8+ recommended).
2. Install the dependencies using pip:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the menu-driven analysis script:
   ```bash
   python analyzer.py
   ```
4. Follow the interactive menu prompts to:
   - **View** the raw DataFrames.
   - **Add** new student records and subject marks.
   - **Clean** missing marks using different `fillna()` strategies (0, custom constant, or subject average).
   - **Merge** students and marks on `student_id`.
   - **Group and Aggregate** metrics dynamically (by Subject, Class, or Student).
   - **Export** a custom Markdown performance report.

---

## Core Pandas Concepts Covered in the CLI

### 1. DataFrame
A **`DataFrame`** is a 2-dimensional tabular data structure. 
In the program:
- Data is dynamically concatenated using `pd.concat()` when adding student profiles or marks.
- Checked using `.empty` and printed as pretty CLI tables via `tabulate`.

### 2. read_csv()
Loads student profiles and marks files.
* **Code Implementation**:
  ```python
  # Treating 'N/A' as NaN values
  df_marks = pd.read_csv('marks.csv', na_values=['N/A'])
  ```

### 3. fillna()
Handles missing grades. The user dynamically decides how to fill `NaN` marks via the menu:
* **Option 1**: Fill with `0` (represents missed exams).
  ```python
  df_clean_marks['marks'] = df_clean_marks['marks'].fillna(0)
  ```
* **Option 2**: Fill with a custom numeric score.
  ```python
  df_clean_marks['marks'] = df_clean_marks['marks'].fillna(fill_val)
  ```
* **Option 3**: Fill with subject averages.
  ```python
  subject_means = df_clean_marks.groupby('subject')['marks'].transform('mean')
  df_clean_marks['marks'] = df_clean_marks['marks'].fillna(subject_means).fillna(0)
  ```

### 4. merge()
Combines both student details and test marks:
* **Code Implementation**:
  ```python
  df_merged = pd.merge(df_students, df_clean_marks, on='student_id', how='inner')
  ```

### 5. groupby()
Groups records and aggregates averages. The user chooses how to group:
- **By Subject**: `df_merged.groupby('subject')['marks'].agg(...)`
- **By Class**: `df_merged.groupby('class')['marks'].agg(...)`
- **By Student**: `df_merged.groupby(['student_id', 'name', 'class'])['marks'].agg(...)`
