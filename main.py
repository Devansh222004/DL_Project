et import load_dataset, calculate_prevalence
from bmi_utils import add_bmi_categories
from model import train_model, predict_diabetes
from visualization import plot_diabetes_distribution, plot_bmi_vs_age

# Load Dataset
print("\n===== Loading Dataset =====")
df = load_dataset()
print(df)

# Add BMI Categories
print("\n===== Adding BMI Categories =====")
df = add_bmi_categories(df)
print(df[["BMI", "BMI_Category"]])

# Calculate Diabetes Prevalence
print("\n===== Calculating Prevalence =====")
calculate_prevalence(df)

# Train Machine Learning Model
print("\n===== Training Model =====")
model = train_model(df)

# User Prediction
print("\n===== Diabetes Risk Prediction =====")
age = int(input("Enter Age: "))
bmi = float(input("Enter BMI: "))
family = int(input("Family History (1 = Yes, 0 = No): "))
ses = int(input("Socio Economic Class (1-5): "))

predict_diabetes(model, age, bmi, family, ses)

# Visualizations
plot_diabetes_distribution(df)
plot_bmi_vs_age(df)