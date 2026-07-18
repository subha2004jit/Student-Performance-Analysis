import pandas as pd

# Load dataset
df = pd.read_csv("data/students.csv")

# First 5 Rows
print("First 5 Rows:")
print(df.head())

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Average Scores
print("\nAverage Scores:")
print(df[["math score", "reading score", "writing score"]].mean())

# Create Total Score
df["Total Score"] = (
    df["math score"] +
    df["reading score"] +
    df["writing score"]
)

# Top 10 Students
print("\nTop 10 Students:")
print(df.sort_values("Total Score", ascending=False).head(10))


import matplotlib.pyplot as plt
import seaborn as sns

# Math Score Distribution
plt.figure(figsize=(8,5))
sns.histplot(df["math score"], bins=20)

plt.title("Math Score Distribution")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")

plt.savefig("images/math_distribution.png")

plt.show() 


# Gender-wise Average Scores

gender_avg = df.groupby("gender")[["math score", "reading score", "writing score"]].mean()

gender_avg.plot(kind="bar", figsize=(8,5))

plt.title("Average Scores by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Score")

plt.savefig("images/gender_score.png")

plt.show()

# Correlation Heatmap

plt.figure(figsize=(6,5))

sns.heatmap(
    df[["math score", "reading score", "writing score"]].corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.savefig("images/heatmap.png")

plt.show()

# Box Plot of Scores

plt.figure(figsize=(8,5))

sns.boxplot(
    data=df[["math score", "reading score", "writing score"]]
)

plt.title("Box Plot of Student Scores")
plt.xlabel("Subjects")
plt.ylabel("Scores")

plt.savefig("images/boxplot.png")

plt.show()


# Lunch vs Math Score

plt.figure(figsize=(8,5))

sns.barplot(
    x="lunch",
    y="math score",
    data=df
)

plt.title("Lunch vs Math Score")
plt.xlabel("Lunch Type")
plt.ylabel("Average Math Score")

plt.savefig("images/lunch_score.png")

plt.show()


# Test Preparation Course Analysis

plt.figure(figsize=(8,5))

sns.barplot(
    x="test preparation course",
    y="reading score",
    data=df
)

plt.title("Test Preparation Course vs Reading Score")
plt.xlabel("Test Preparation Course")
plt.ylabel("Average Reading Score")

plt.savefig("images/test_preparation.png")

plt.show()


print("\n========== PROJECT INSIGHTS ==========")

print("1. Students who completed the test preparation course scored higher.")
print("2. Reading and Writing scores have a strong positive correlation.")
print("3. Students with standard lunch generally performed better.")
print("4. Math scores show more variation than Reading and Writing scores.")
print("5. The dataset contains no missing values.")



