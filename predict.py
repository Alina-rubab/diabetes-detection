import pickle
import numpy as np

# trained model load karo
with open("diabetes_model.pkl", "rb") as file:
    model = pickle.load(file)

print(" Diabetes Prediction System ")
print("Please enter the following details:\n")

# User se input lena
Pregnancies = int(input("Number of Pregnancies: "))
Glucose = int(input("Glucose Level: "))
BloodPressure = int(input("Blood Pressure: "))
SkinThickness = int(input("Skin Thickness: "))
Insulin = int(input("Insulin Level: "))
BMI = float(input("BMI: "))
DiabetesPedigreeFunction = float(input("Diabetes Pedigree Function: "))
Age = int(input("Age: "))

# Input ko array me convert karna
sample_input = np.array([[Pregnancies, Glucose, BloodPressure, SkinThickness,
                          Insulin, BMI, DiabetesPedigreeFunction, Age]])

# Prediction
prediction = model.predict(sample_input)

print("\n Prediction Result:")
if prediction[0] == 1:
    print("🔴 Patient is likely to have Diabetes")
else:
    print("🟢 Patient is NOT likely to have Diabetes")
