import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix


def train_model(df):
    X = df[["Age", "BMI", "FamilyHistory", "SocioEconomicClass"]]
    y = df["Diabetes"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    model = LogisticRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)

    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    print("Confusion Matrix:")
    print(cm)

    return model


def predict_diabetes(model, age, bmi, family, ses):
    user_data = np.array([[age, bmi, family, ses]])

    prediction = model.predict(user_data)

    if prediction[0] == 1:
        print("\n⚠ High Risk of Type 2 Diabetes")
    else:
        print("\n✓ Low Risk of Type 2 Diabetes")