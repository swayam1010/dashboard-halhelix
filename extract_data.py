import pandas as pd
import json
import openpyxl

# Load the Excel file
excel_file = 'Dashboards.xlsx'
df = pd.read_excel(excel_file, sheet_name='Curriculum ', header=None)

# Extract curriculum details
curriculum_info = {
    "university": "Anna University",
    "degree": "BE",
    "department": "CSE",
    "version": "2021",
    "total_courses": 59,
    "total_credits": 162,
    "total_hours": 3135
}

# Extract course details (rows 6-64)
courses = []
for idx in range(6, 60):  # Course rows
    row = df.iloc[idx]
    if pd.notna(row[1]) and pd.notna(row[2]):
        course = {
            "sn": int(row[1]) if pd.notna(row[1]) and str(row[1]).isdigit() else None,
            "semester": str(row[2]) if pd.notna(row[2]) else None,
            "course_name": str(row[3]) if pd.notna(row[3]) else None,
            "type": str(row[4]) if pd.notna(row[4]) else None,
            "course_level": str(row[5]) if pd.notna(row[5]) else None,
            "category": str(row[6]) if pd.notna(row[6]) else None,
            "lecture_hours": int(row[7]) if pd.notna(row[7]) and str(row[7]).replace('.','').isdigit() else 0,
            "tutorial_hours": int(row[8]) if pd.notna(row[8]) and str(row[8]).replace('.','').isdigit() else 0,
            "practical_hours": int(row[9]) if pd.notna(row[9]) and str(row[9]).replace('.','').isdigit() else 0,
            "credits": int(row[10]) if pd.notna(row[10]) and str(row[10]).replace('.','').isdigit() else 0,
            "total_hours": int(row[11]) if pd.notna(row[11]) and str(row[11]).replace('.','').isdigit() else 0
        }
        if course["course_name"] and course["course_name"] != "nan":
            courses.append(course)

# Extract semester-wise distribution
semester_distribution = []
for idx in range(6, 16):
    row = df.iloc[idx]
    if pd.notna(row[13]) and str(row[13]).startswith("Sem-"):
        sem_data = {
            "semester": str(row[13]),
            "courses": int(row[14]) if pd.notna(row[14]) else 0,
            "credits": int(row[15]) if pd.notna(row[15]) else 0,
            "hours": int(row[16]) if pd.notna(row[16]) else 0
        }
        semester_distribution.append(sem_data)

# Extract distribution by class type
class_distribution = []
for idx in range(6, 16):
    row = df.iloc[idx]
    if pd.notna(row[19]) and str(row[19]).startswith("Sem-"):
        class_data = {
            "semester": str(row[19]),
            "lecture": int(row[20]) if pd.notna(row[20]) else 0,
            "practical": int(row[21]) if pd.notna(row[21]) else 0,
            "project": int(row[22]) if pd.notna(row[22]) else 0,
            "internship": int(row[23]) if pd.notna(row[23]) else 0,
            "total": int(row[24]) if pd.notna(row[24]) else 0,
            "lecture_percent": float(row[25]) if pd.notna(row[25]) else 0,
            "practical_percent": float(row[26]) if pd.notna(row[26]) else 0,
            "project_percent": float(row[27]) if pd.notna(row[27]) else 0,
            "internship_percent": float(row[28]) if pd.notna(row[28]) else 0
        }
        class_distribution.append(class_data)

# Extract core vs elective distribution
core_elective_distribution = []
for idx in range(23, 31):
    row = df.iloc[idx]
    if pd.notna(row[19]) and str(row[19]).startswith("Sem-"):
        dist_data = {
            "semester": str(row[19]),
            "core_courses": int(row[20]) if pd.notna(row[20]) else 0,
            "elective_courses": int(row[21]) if pd.notna(row[21]) else 0,
            "total_courses": int(row[22]) if pd.notna(row[22]) else 0,
            "core_percent": float(row[23]) if pd.notna(row[23]) else 0,
            "elective_percent": float(row[24]) if pd.notna(row[24]) else 0
        }
        core_elective_distribution.append(dist_data)

# Extract category distribution
category_distribution = []
for idx in range(68, 77):
    row = df.iloc[idx]
    if pd.notna(row[19]) and str(row[19]).startswith("Sem-"):
        cat_data = {
            "semester": str(row[19]),
            "technology": int(row[20]) if pd.notna(row[20]) else 0,
            "science": int(row[21]) if pd.notna(row[21]) else 0,
            "math": int(row[22]) if pd.notna(row[22]) else 0,
            "humanities": int(row[23]) if pd.notna(row[23]) else 0,
            "others": int(row[24]) if pd.notna(row[24]) else 0,
            "total": int(row[25]) if pd.notna(row[25]) else 0
        }
        category_distribution.append(cat_data)

# Combine all data
dashboard_data = {
    "curriculum_info": curriculum_info,
    "courses": courses,
    "analytics": {
        "semester_distribution": semester_distribution,
        "class_distribution": class_distribution,
        "core_elective_distribution": core_elective_distribution,
        "category_distribution": category_distribution
    }
}

# Save to JSON
with open('dashboard-app/public/data.json', 'w') as f:
    json.dump(dashboard_data, f, indent=2)

print("Data extracted successfully!")
print(f"Total courses: {len(courses)}")
print(f"Semester distributions: {len(semester_distribution)}")
print(f"Class distributions: {len(class_distribution)}")
print(f"Core/Elective distributions: {len(core_elective_distribution)}")
print(f"Category distributions: {len(category_distribution)}")
