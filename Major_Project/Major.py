# Student Performance Progression & Risk Analyzer

'''This project analyzes student exam scores to detect academic risks using statistical methods.
   It calculates consistency, difficulty index, and risk levels,
   and visualizes trends using Matplotlib 
   to support data-driven academic decisions.'''

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# 1. Load Dataset
data = pd.read_csv("StudentsPerformance.csv", encoding='utf-8')

print("Dataset Loaded Successfully\n")
print(data.head())
# 2. Select Score Columns
scores = data[['math score', 'reading score', 'writing score']]
# 3. Overall Performance Analysis
data['average_score'] = scores.mean(axis=1)

print("\nAverage Score Statistics:")
print(data['average_score'].describe())
# 4. Consistency Score (Std Deviation)
data['consistency_score'] = scores.std(axis=1)

print("\nConsistency Score (Lower = More Consistent)")
print(data['consistency_score'].head())
# 5. Risk Analyzer (Threshold Logic)

def risk_level(avg):
    if avg < 50:
        return "High Risk"
    elif avg < 70:
        return "Medium Risk"
    else:
        return "Low Risk"

data['risk_level'] = data['average_score'].apply(risk_level)

print("\nRisk Level Distribution:")
print(data['risk_level'].value_counts())
# 6. Subject Difficulty Index

difficulty_index = 100 - scores.mean()

print("\nSubject Difficulty Index:")
print(difficulty_index)
# 7. Visualization Section


# a) Average Score Distribution
plt.figure()
plt.hist(data['average_score'], bins=20)
plt.title("Average Score Distribution")
plt.xlabel("Average Score")
plt.ylabel("Number of Students")
plt.show()

# b) Box Plot (Subject-wise Analysis)
plt.figure()
plt.boxplot(scores, labels=scores.columns)
plt.title("Subject-wise Score Distribution")
plt.ylabel("Scores")
plt.show()

# c) Risk Level Count Plot
risk_counts = data['risk_level'].value_counts()

plt.figure()
plt.bar(risk_counts.index, risk_counts.values)
plt.title("Student Risk Level Analysis")
plt.xlabel("Risk Level")
plt.ylabel("Number of Students")
plt.show()

# d) Consistency vs Average Score
plt.figure()
plt.scatter(data['average_score'], data['consistency_score'])
plt.title("Consistency vs Performance")
plt.xlabel("Average Score")
plt.ylabel("Consistency Score (Std Dev)")
plt.show()

print("\nProject Analysis Completed Successfully!")
