import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("grades.csv")

names = df['Name']
grades = df['Grade']

plt.bar(names, grades)
plt.title("Student grdes")
plt.xlabel("Student")
plt.ylabel("Grade")
plt.show()
