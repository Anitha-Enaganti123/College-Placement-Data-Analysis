# ============================================
# College Placement Data Analysis Project
# ============================================

# 1️⃣ Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# ============================================
# 2️⃣ Load Dataset
# ============================================
df = pd.read_csv("college_student_placement_dataset.csv")

print("First 5 rows:")
print(df.head())

# ============================================
# 3️⃣ Data Understanding
# ============================================
print("\nDataset Shape:", df.shape)
print("\nColumn Names:")
print(df.columns)

print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# ============================================
# 4️⃣ Data Cleaning & Preprocessing
# ============================================
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Convert categorical columns to numerical
df['Placement'] = df['Placement'].map({'Yes': 1, 'No': 0})
df['Internship_Experience'] = df['Internship_Experience'].map({'Yes': 1, 'No': 0})

print("\nAfter preprocessing:")
print(df.head())

# ============================================
# 5️⃣ Exploratory Data Analysis (EDA)
# ============================================

# Placement Distribution
plt.figure(figsize=(6,4))
sns.countplot(x='Placement', data=df)
plt.xticks([0,1], ['Not Placed', 'Placed'])
plt.title("Placement Distribution")
plt.show()

# CGPA vs Placement
plt.figure(figsize=(6,4))
sns.boxplot(x='Placement', y='CGPA', data=df)
plt.xticks([0,1], ['Not Placed', 'Placed'])
plt.title("CGPA vs Placement")
plt.show()

# Internship Impact on Placement
plt.figure(figsize=(6,4))
sns.countplot(x='Internship_Experience', hue='Placement', data=df)
plt.xticks([0,1], ['No Internship', 'Internship'])
plt.title("Internship Impact on Placement")
plt.legend(['Not Placed', 'Placed'])
plt.show()

# Communication Skills vs Placement
plt.figure(figsize=(6,4))
sns.boxplot(x='Placement', y='Communication_Skills', data=df)
plt.xticks([0,1], ['Not Placed', 'Placed'])
plt.title("Communication Skills vs Placement")
plt.show()

# Projects Completed vs Placement
plt.figure(figsize=(6,4))
sns.boxplot(x='Placement', y='Projects_Completed', data=df)
plt.xticks([0,1], ['Not Placed', 'Placed'])
plt.title("Projects Completed vs Placement")
plt.show()

# Academic Performance vs Placement
plt.figure(figsize=(6,4))
sns.boxplot(x='Placement', y='Academic_Performance', data=df)
plt.xticks([0,1], ['Not Placed', 'Placed'])
plt.title("Academic Performance vs Placement")
plt.show()

# Extra Curricular Activities vs Placement
plt.figure(figsize=(6,4))
sns.boxplot(x='Placement', y='Extra_Curricular_Score', data=df)
plt.xticks([0,1], ['Not Placed', 'Placed'])
plt.title("Extra Curricular Activities vs Placement")
plt.show()

# ============================================
# 6️⃣ Correlation Analysis
# ============================================
plt.figure(figsize=(10,6))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()

# ============================================
# 7️⃣ Key Metrics & Insights
# ============================================
overall_placement_rate = df['Placement'].mean() * 100
internship_placement_rate = df[df['Internship_Experience'] == 1]['Placement'].mean() * 100
no_internship_rate = df[df['Internship_Experience'] == 0]['Placement'].mean() * 100

print("\n📊 Key Insights")
print(f"Overall Placement Rate: {overall_placement_rate:.2f}%")
print(f"Placement Rate with Internship: {internship_placement_rate:.2f}%")
print(f"Placement Rate without Internship: {no_internship_rate:.2f}%")

# ============================================
# 8️⃣ Conclusion
# ============================================
print("\n✅ Conclusion:")
print("• Placements are influenced by both academic and non-academic factors.")
print("• Internship experience significantly increases placement chances.")
print("• Communication skills and project experience play a major role.")
print("• CGPA alone does not guarantee placement success.")
