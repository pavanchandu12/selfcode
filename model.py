import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


data = pd.read_csv("student_pass_fail.csv")
print("Dataset:")
print(data)


print("\nDataset Information:")
print(data.info())


X = data[['StudyHours']]   # Feature
y = data['Result']         # Label


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


model = LogisticRegression()

model.fit(X_train, y_train)
print("\nModel training completed.")


y_pred = model.predict(X_test)
print("\nPredicted Results on Test Data:")
print(y_pred)


accuracy = accuracy_score(y_test, y_pred)
print("\nModel Accuracy:", accuracy)


new_student = [[3]]  # Study hours = 6
prediction = model.predict(new_student)

print("\nNew Student Prediction:")
if prediction[0] == 1:
    print("Student will PASS")
else:
    print("Student will FAIL")
