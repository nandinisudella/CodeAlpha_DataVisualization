import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("StudentsPerformance.csv")

#display the first 5rows
print(df.head())

print(df.info())
print(df.describe())

# Gender Bar Chart
plt.figure(figsize=(6,5))
df["Gender"].value_counts().plot(kind="bar")
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Students")
plt.savefig("images/gender_bar_chart.png")
plt.show()

# Age distribution Histogram
plt.figure(figsize=(8,5))
plt.hist(df["Age"], bins=10)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Students")
plt.savefig("images/age_histogram.png")
plt.show()

# GPA distribution Histogram
plt.figure(figsize=(8,5))
plt.hist(df["GPA"], bins=10)
plt.title("GPA Distribution")
plt.xlabel("GPA")
plt.ylabel("Number of Students")
plt.savefig("images/gpa_histogram.png")
plt.show()

# age vs gpa (Scatter Plot)
plt.figure(figsize=(8,5))
plt.scatter(df["Age"], df["GPA"])
plt.title("Age vs GPA")
plt.xlabel("Age")
plt.ylabel("GPA")
plt.savefig("images/age_gpa_scatter.png")
plt.show()

#gpa Box Plot
plt.figure(figsize=(8,5))
sns.boxplot(x=df["GPA"])
plt.title("GPA Box Plot")
plt.savefig("images/gpa_boxplot.png")
plt.show()

# parential education (Pie Chart)
plt.figure(figsize=(7,7))
df["ParentalEducation"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.title("Parental Education Distribution")
plt.ylabel("")
plt.savefig("images/parental_education_pie.png")
plt.show()

#correlation Heatmap
plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("images/heatmap.png")
plt.show()

#gpa by gender(bar chart)
plt.figure(figsize=(6,5))
sns.barplot(data=df, x="Gender", y="GPA")
plt.title("Average GPA by Gender")
plt.xlabel("Gender")
plt.ylabel("Average GPA")
plt.savefig("images/gpa_by_gender.png")
plt.show()

#study time vs gpa(scatter plot)
plt.figure(figsize=(8,5))
plt.scatter(df["StudyTimeWeekly"], df["GPA"])
plt.title("Study Time vs GPA")
plt.xlabel("Study Time per Week")
plt.ylabel("GPA")
plt.savefig("images/studytime_vs_gpa.png")
plt.show()

#grade class distribution(count plot)
plt.figure(figsize=(6,5))
sns.countplot(data=df, x="GradeClass")
plt.title("Grade Class Distribution")
plt.xlabel("Grade Class")
plt.ylabel("Number of Students")
plt.savefig("images/gradeclass_distribution.png")
plt.show()
