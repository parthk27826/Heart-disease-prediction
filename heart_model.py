# Step 2: train the model
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# keep_default_na=False so the word "None" is not treated as empty
df = pd.read_csv("heart_simple.csv", keep_default_na=False)

# words -> numbers
df["Sex"] = df["Sex"].map({"Male": 1, "Female": 0})
df["ChestPain"] = df["ChestPain"].map({"None": 0, "Light pain": 1, "Moderate": 2, "Typical": 3})
df["Exercise"] = df["Exercise"].map({"No": 0, "Yes": 1})
df["HeartDisease"] = df["HeartDisease"].map({"No": 0, "Yes": 1})

X = df[["Age", "Sex", "ChestPain", "BloodPressure", "Cholesterol", "MaxHeartRate", "Exercise"]]
y = df["HeartDisease"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = LogisticRegression()
model.fit(X_train, y_train)

print("Accuracy:", model.score(X_test, y_test))

joblib.dump(model, "heart_disease_model.joblib")
joblib.dump(scaler, "scaler.joblib")
print("Model saved!")
