
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import matplotlib.pyplot as plt

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                    2, 3, 4, 5, 6, 7, 8, 9, 1, 10],
    "Marks": [35, 40, 45, 50, 55, 60, 65, 70, 75, 80,
              42, 47, 52, 57, 62, 67, 72, 77, 33, 85]
}

df = pd.DataFrame(data)

print("Student Dataset:")
print(df)

X = df[["Study_Hours"]]
y = df["Marks"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\nModel Evaluation:")
print("Mean Absolute Error:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

study_hours = pd.DataFrame({"Study_Hours": [6]})
predicted_marks = model.predict(study_hours)

print("\nPrediction:")
print("Study Hours:", 6)
print("Predicted Marks:", round(predicted_marks[0], 2))

plt.scatter(X, y)
plt.plot(X, model.predict(X), color="red")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Student Marks Prediction")
plt.savefig("ml_prediction_graph.png")
plt.show()

print("\nMachine Learning Model Completed Successfully!")
