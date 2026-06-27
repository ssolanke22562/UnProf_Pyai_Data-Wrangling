"""
Interactive Student Marks Analysis Project (Menu-Driven & User-Defined)
-------------------------------------------------------------
This script provides an interactive CLI to demonstrate pandas operations:
- DataFrame: Modifying and analyzing 2D tabular datasets.
- read_csv(): Reading user-defined or default CSV data sources.
- fillna(): Interactive options to clean missing marks (fill with 0, a custom value, or mean).
- merge(): Combining student profiles and exam marks.
- groupby(): Grouping and aggregating data by subject, class, or individual.

Author: Antigravity AI
Date: 2026-06-27
"""

import os
import pandas as pd
from tabulate import tabulate

STUDENTS_FILE = 'students.csv'
MARKS_FILE = 'marks.csv'

def load_datasets():
    """Load datasets or create default ones if they don't exist."""
    # Check if files exist. If not, create default empty files with headers.
    if not os.path.exists(STUDENTS_FILE):
        df_students = pd.DataFrame(columns=['student_id', 'name', 'class'])
        df_students.to_csv(STUDENTS_FILE, index=False)
    else:
        df_students = pd.read_csv(STUDENTS_FILE)

    if not os.path.exists(MARKS_FILE):
        df_marks = pd.DataFrame(columns=['student_id', 'subject', 'marks'])
        df_marks.to_csv(MARKS_FILE, index=False)
    else:
        # Load marks, treating 'N/A' and empty cells as NaN values
        df_marks = pd.read_csv(MARKS_FILE, na_values=['N/A'])
        df_marks['marks'] = pd.to_numeric(df_marks['marks'], errors='coerce')
        
    return df_students, df_marks

def save_dataframe_to_csv(df, filepath):
    """Saves a dataframe back to its CSV source file."""
    df.to_csv(filepath, index=False)

def display_menu():
    print("\n" + "=" * 50)
    print("      STUDENT MARKS ANALYSIS DASHBOARD")
    print("=" * 50)
    print("1. View Current Datasets (Students & Marks)")
    print("2. Add New Student Profile")
    print("3. Add New Marks Entry")
    print("4. Clean Missing Data (fillna Options)")
    print("5. Merge Datasets (Merge on student_id)")
    print("6. Group & Analyze Data (groupby Options)")
    print("7. Export Summary Report")
    print("8. Exit")
    print("=" * 50)

def main():
    # Load initially
    df_students, df_marks = load_datasets()
    
    # Store cleaning and merging states
    df_clean_marks = df_marks.copy()
    df_merged = None
    cleaned_flag = False
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()
        
        if choice == '1':
            # Option 1: View Current Datasets
            # Reload to capture any manual edits to CSV files
            df_students, df_marks = load_datasets()
            if not cleaned_flag:
                df_clean_marks = df_marks.copy()
                
            print("\n--- Current Student Profiles ---")
            if df_students.empty:
                print("No student records found.")
            else:
                print(tabulate(df_students, headers='keys', tablefmt='psql', showindex=False))
                
            print("\n--- Current Marks Dataset (Uncleaned) ---")
            if df_marks.empty:
                print("No marks records found.")
            else:
                # Format NaN values for clear display
                df_display = df_marks.copy()
                df_display['marks'] = df_display['marks'].apply(lambda x: 'NaN' if pd.isna(x) else x)
                print(tabulate(df_display, headers='keys', tablefmt='psql', showindex=False))
                
        elif choice == '2':
            # Option 2: Add New Student Profile
            print("\n--- Add New Student Profile ---")
            try:
                s_id = int(input("Enter Student ID (e.g., 107): ").strip())
                if s_id in df_students['student_id'].values:
                    print(f"Warning: Student ID {s_id} already exists. Record was not added.")
                    continue
                name = input("Enter Student Name: ").strip()
                if not name:
                    print("Error: Student name cannot be empty.")
                    continue
                s_class = input("Enter Class (e.g., Class 10A): ").strip()
                if not s_class:
                    print("Error: Class name cannot be empty.")
                    continue
                
                # Append to DataFrame
                new_student = pd.DataFrame([{'student_id': s_id, 'name': name, 'class': s_class}])
                df_students = pd.concat([df_students, new_student], ignore_index=True)
                save_dataframe_to_csv(df_students, STUDENTS_FILE)
                print(f"Success: Added student '{name}' ({s_id}) successfully.")
            except ValueError:
                print("Error: Student ID must be an integer.")
                
        elif choice == '3':
            # Option 3: Add New Marks Entry
            print("\n--- Add New Marks Entry ---")
            try:
                s_id = int(input("Enter Student ID (must match an existing student): ").strip())
                if s_id not in df_students['student_id'].values:
                    print(f"Warning: Student ID {s_id} does not exist in student profiles. Add them first.")
                    continue
                subject = input("Enter Subject (e.g., Math, Science): ").strip()
                if not subject:
                    print("Error: Subject cannot be empty.")
                    continue
                    
                marks_input = input("Enter Marks (leave blank or type 'N/A' for missing/NaN): ").strip()
                if marks_input == "" or marks_input.upper() == 'N/A':
                    mark_val = None
                else:
                    mark_val = float(marks_input)
                    if mark_val < 0 or mark_val > 100:
                        print("Warning: Marks should normally be between 0 and 100.")
                
                # Append to DataFrame
                new_mark = pd.DataFrame([{'student_id': s_id, 'subject': subject, 'marks': mark_val}])
                df_marks = pd.concat([df_marks, new_mark], ignore_index=True)
                save_dataframe_to_csv(df_marks, MARKS_FILE)
                cleaned_flag = False  # Reset cleaning flag since data has changed
                print(f"Success: Added marks entry for Student ID {s_id} in {subject}.")
            except ValueError:
                print("Error: Marks must be a valid number or left blank.")
                
        elif choice == '4':
            # Option 4: Clean Missing Data (fillna Options)
            print("\n--- Clean Missing Data using fillna() ---")
            missing_count = df_marks['marks'].isna().sum()
            print(f"Current missing values: {missing_count}")
            
            if missing_count == 0:
                print("No missing values to clean. Proceeding with existing data.")
                df_clean_marks = df_marks.copy()
                cleaned_flag = True
                continue
                
            print("Choose how you want to fill missing (NaN) values:")
            print("1. Fill with 0 (Standard default for missed exams)")
            print("2. Fill with a custom constant score (user-defined)")
            print("3. Fill with subject-wise average marks")
            
            clean_choice = input("Enter your option (1-3): ").strip()
            df_clean_marks = df_marks.copy()
            
            if clean_choice == '1':
                # fillna with 0
                df_clean_marks['marks'] = df_clean_marks['marks'].fillna(0)
                print("-> Filled all missing values with 0 using fillna(0).")
                cleaned_flag = True
            elif clean_choice == '2':
                # fillna with custom value
                try:
                    fill_val = float(input("Enter custom fill value: ").strip())
                    df_clean_marks['marks'] = df_clean_marks['marks'].fillna(fill_val)
                    print(f"-> Filled all missing values with {fill_val} using fillna({fill_val}).")
                    cleaned_flag = True
                except ValueError:
                    print("Error: Input must be a valid number.")
            elif clean_choice == '3':
                # fillna with subject-wise mean
                # Calculate subject-wise average
                subject_means = df_clean_marks.groupby('subject')['marks'].transform('mean')
                # In case some subjects have no marks at all, fill those remaining NaNs with 0
                df_clean_marks['marks'] = df_clean_marks['marks'].fillna(subject_means).fillna(0)
                print("-> Filled missing marks with respective subject-wise average using transform() and fillna().")
                cleaned_flag = True
            else:
                print("Invalid option. Cleaning skipped.")
                
            if cleaned_flag:
                print("\nPreview of Cleaned Marks DataFrame:")
                print(tabulate(df_clean_marks.head(10), headers='keys', tablefmt='psql', showindex=False))
                
        elif choice == '5':
            # Option 5: Merge Datasets
            print("\n--- Merge Datasets using merge() ---")
            if not cleaned_flag:
                print("Warning: Marks dataset has not been explicitly cleaned. Running auto-clean with default (0) first.")
                df_clean_marks = df_marks.copy()
                df_clean_marks['marks'] = df_clean_marks['marks'].fillna(0)
                cleaned_flag = True
                
            # Perform inner join on student_id
            df_merged = pd.merge(df_students, df_clean_marks, on='student_id', how='inner')
            print(f"-> Successfully merged Student Profiles and Cleaned Marks on 'student_id'.")
            print(f"-> Total joined records: {len(df_merged)}")
            print("\nPreview of Merged DataFrame:")
            if df_merged.empty:
                print("Merged dataset is empty (check if student_ids match in both CSVs).")
            else:
                print(tabulate(df_merged.head(10), headers='keys', tablefmt='psql', showindex=False))
                
        elif choice == '6':
            # Option 6: Group and Analyze
            print("\n--- Analyze Data using groupby() ---")
            if df_merged is None or df_merged.empty:
                print("Error: Please merge datasets (Option 5) before performing analysis.")
                continue
                
            print("Select dynamic grouping option:")
            print("1. Group by Subject (Calculate Subject Performance)")
            print("2. Group by Class (Calculate Class Performance)")
            print("3. Group by Student (Calculate Individual Averages)")
            
            group_choice = input("Enter your option (1-3): ").strip()
            
            if group_choice == '1':
                subject_summary = df_merged.groupby('subject')['marks'].agg(
                    Average_Mark='mean',
                    Minimum_Mark='min',
                    Maximum_Mark='max',
                    Total_Students='count'
                ).reset_index()
                print("\nSubject-wise Average Marks:")
                print(tabulate(subject_summary, headers='keys', tablefmt='psql', showindex=False))
                
            elif group_choice == '2':
                class_summary = df_merged.groupby('class')['marks'].agg(
                    Average_Mark='mean',
                    Minimum_Mark='min',
                    Maximum_Mark='max',
                    Total_Students='count'
                ).reset_index()
                print("\nClass-wise Average Marks:")
                print(tabulate(class_summary, headers='keys', tablefmt='psql', showindex=False))
                
            elif group_choice == '3':
                student_summary = df_merged.groupby(['student_id', 'name', 'class'])['marks'].agg(
                    Average_Mark='mean',
                    Subjects_Taken='count'
                ).reset_index()
                print("\nIndividual Student Performance Summary:")
                print(tabulate(student_summary, headers='keys', tablefmt='psql', showindex=False))
            else:
                print("Invalid option. Groupby analysis skipped.")
                
        elif choice == '7':
            # Option 7: Export Summary Report
            print("\n--- Export Summary Report ---")
            if df_merged is None or df_merged.empty:
                print("Error: Merged dataset is required for exporting reports. Run Option 5 first.")
                continue
                
            report_name = input("Enter report filename (default: custom_summary_report.md): ").strip()
            if not report_name:
                report_name = "custom_summary_report.md"
                
            # Perform calculations for report
            subject_summary = df_merged.groupby('subject')['marks'].agg(
                Average_Mark='mean', Minimum_Mark='min', Maximum_Mark='max', Total_Students='count'
            ).reset_index()
            
            class_summary = df_merged.groupby('class')['marks'].agg(
                Average_Mark='mean', Total_Students='count'
            ).reset_index()
            
            student_summary = df_merged.groupby(['student_id', 'name', 'class'])['marks'].agg(
                Average_Mark='mean', Subjects_Taken='count'
            ).reset_index()
            
            report_content = f"""# Custom Student Marks Analysis Report

Generated Report File: `{report_name}`

---

## 1. Subject-Wise Metrics (groupby 'subject')

{tabulate(subject_summary, headers='keys', tablefmt='github', showindex=False)}

---

## 2. Class-Wise Metrics (groupby 'class')

{tabulate(class_summary, headers='keys', tablefmt='github', showindex=False)}

---

## 3. Student-Wise Performance (groupby 'student_id')

{tabulate(student_summary, headers='keys', tablefmt='github', showindex=False)}

---

## Technical Details: Pandas Custom Cleaning Applied
* Cleaned Missing Marks using user-selected choices.
* Merged Datasets on common key: `student_id`.
* Dynamic summaries processed using `groupby()`.
"""
            with open(report_name, 'w') as rf:
                rf.write(report_content)
            print(f"Success: Report generated successfully at [custom_summary_report.md](file:///{os.path.abspath(report_name).replace(os.sep, '/')})")
            
        elif choice == '8':
            print("\nExiting Student Marks Analysis Dashboard. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose an option from 1 to 8.")

if __name__ == '__main__':
    main()
