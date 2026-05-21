import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#Load Dataset
df = pd.read_csv("data/students.csv")

#Print Dataset
print(df)

#Create Total Column
df["total"] = df["Math"] + df["Science"] + df["English"]

#Create Percentage Column
df["percentage"] = (df["total"] / 300 ) * 100

#Grade Function
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    else:
        return "Fail"

#Apply Grade
df["grade"] = df["percentage"].apply(calculate_grade)

#Pass/Fail
topper = df[df["percentage"] == df["percentage"].max()]

#Find Topper
df["result"] = np.where(df["percentage"] >= 40, "Pass", "Fail")
print("\nTopper Details")
print(topper)

#Subject Averages
math_avg =df["Math"].mean()
science_avg = df["Science"].mean()
english_avg = df["English"].mean()

print("Math average: ", math_avg)
print("Science average: ", science_avg)
print("English average: ", english_avg)


#Visualization
subjects = ["Math", "Science", "English"]
averages = [math_avg, science_avg, english_avg]

plt.bar(subjects, averages)

plt.title("Average Grades")
plt.xlabel("Subjects")
plt.ylabel("Average Grades")
plt.show()

#Save Report
df.to_csv("output/final_report.csv", index = False)

print("\nFinal report saved successfully")