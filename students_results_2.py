import pandas as pd

data = {
    "StudyHours": [2, 3, 4, 5, 6, 7, 8, 1, 9],
    "Attendance": [60, 65, 70, 75, 80, 85, 90, 50, 95],
    "PreviousScore": [35, 40, 45, 55, 60, 70, 80, 30, 85],
    "Gender": ["Male", "Female", "Male", "Female", "Male", "Female", "Male", "Female", "Male"],
    "Result": [0, 0, 0, 1, 1, 1, 1, 0, 1]
}

df = pd.DataFrame(data)
df.to_csv("student_performance.csv", index=False)

print(df)
