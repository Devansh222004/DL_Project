import matplotlib.pyplot as plt


def plot_diabetes_distribution(df):
    plt.figure(figsize=(8, 5))

    plt.bar(
        ["Non-Diabetic", "Diabetic"],
        [
            len(df[df["Diabetes"] == 0]),
            len(df[df["Diabetes"] == 1])
        ]
    )

    plt.title("Diabetes Distribution")
    plt.xlabel("Category")
    plt.ylabel("Number of People")

    plt.show()



def plot_bmi_vs_age(df):
    plt.figure(figsize=(8, 5))

    colors = ["blue" if x == 0 else "red" for x in df["Diabetes"]]

    plt.scatter(df["BMI"], df["Age"], c=colors)

    plt.xlabel("BMI")
    plt.ylabel("Age")
    plt.title("BMI vs Age (Red = Diabetic)")

    plt.show()