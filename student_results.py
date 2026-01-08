import pandas as pd

data = {
    "StudyHours": [1,2,3,4,5,6,7,8,9],
    "Result": [0,0,0,0,1,1,1,1,1]
}

df = pd.DataFrame(data)
df.to_csv("student_pass_fail.csv", index=False)

print(df)
