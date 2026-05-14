
def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Pre-Obese"
    elif bmi < 35:
        return "Obese Class I"
    else:
        return "Obese Class II"


def add_bmi_categories(df):
    df["BMI_Category"] = df["BMI"].apply(bmi_category)
    return df