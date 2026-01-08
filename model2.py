# ===============================
# Student Performance Prediction
# Classification Project
# ===============================

# 1. Import required libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 2. Load dataset
data = pd.read_csv("student_performance.csv")

print("=== Dataset ===")
print(data)

print("\n=== Dataset Info ===")
print(data.info())

# 3. Encode categorical feature (Gender)
data['Gender'] = data['Gender'].map({'Male': 1, 'Female': 0})

print("\n=== Dataset After Encoding ===")
print(data)

# 4. Separate features and target
X = data[['StudyHours', 'Attendance', 'PreviousScore', 'Gender']]
y = data['Result']

# 5. Feature scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 6. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# 7. Initialize and train model
model = LogisticRegression()
model.fit(X_train, y_train)

print("\nModel training completed.")

# 8. Make predictions
y_pred = model.predict(X_test)

# 9. Evaluate model
accuracy = accuracy_score(y_test, y_pred)
print("\n=== Model Evaluation ===")
print("Accuracy:", accuracy)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# 10. Test with new student data
new_student = [[6, 82, 65, 1]]  # StudyHours, Attendance, PreviousScore, Gender(Male)
new_student_scaled = scaler.transform(new_student)

prediction = model.predict(new_student_scaled)

print("\n=== New Student Prediction ===")
if prediction[0] == 1:
    print("Student will PASS")
else:
    print("Student will FAIL")
