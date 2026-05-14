import pandas as pd


def load_dataset():
    data = {
        "Age": [35, 42, 50, 60, 67, 29, 48, 55, 39, 70],
        "BMI": [22.5, 28.4, 31.2, 35.5, 29.8, 20.1, 26.5, 33.2, 24.3, 36.1],
        "FamilyHistory": [0, 1, 1, 1, 1, 0, 0, 1, 0, 1],
        "SocioEconomicClass": [3, 2, 1, 1, 2, 4, 3, 2, 4, 1],
        "Diabetes": [0, 1, 1, 1, 1, 0, 0, 1, 0, 1]
    }

    return pd.DataFrame(data)


def calculate_prevalence(df):
    total_people = len(df)
    diabetic_people = df["Diabetes"].sum()

    prevalence = (diabetic_people / total_people) * 100

    print(f"Total People: {total_people}")
    print(f"Diabetic People: {diabetic_people}")
    print(f"Prevalence: {prevalence:.2f}%")