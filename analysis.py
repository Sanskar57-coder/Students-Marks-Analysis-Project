import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# DATA IMPORT
# ==========================================

df = pd.read_csv(
    r"C:/Users/bittu/Downloads/student_marks_analysis_data.csv"
)


# ==========================================
# DATA CLEANING
# ==========================================

df['Math'] = df['Math'].fillna(df['Math'].mean()).round()
df['Science'] = df['Science'].fillna(df['Science'].mean()).round()
df['English'] = df['English'].fillna(df['English'].mean()).round()
df['Computer'] = df['Computer'].fillna(df['Computer'].mean()).round()
df['Attendance'] = df['Attendance'].fillna(df['Attendance'].mean()).round()

print(df.isnull().sum())


# ==========================================
# CHECK DUPLICATES
# ==========================================

print(df.duplicated().sum())


# ==========================================
# DATA EXPLORATION
# ==========================================

print(df.shape)
print(df.info())
print(df.describe())


# ==========================================
# FEATURE ENGINEERING
# ==========================================

# Total Marks

df['Total_marks'] = (df['Math']+ df['Science']+ df['English']+ df['Computer'])

print(
    df[
        [
            'Name',
            'Math',
            'Science',
            'English',
            'Computer',
            'Total_marks'
        ]
    ]
)


# Percentage

df['Maximum_marks'] = 400

df['Percentage'] = (df['Total_marks']/ df['Maximum_marks']* 100
)


# Grade Function

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    elif p >= 40:
        return "F"

    return "F"


df['grade'] = df['Percentage'].apply(grade)


# ==========================================
# STUDENT ANALYSIS
# ==========================================

print("Topper:")
print(
    df[['Name', 'Percentage']].sort_values('Percentage', ascending=False).head(1))


print("Top 5")
print(df.sort_values('Percentage', ascending=False).head())


print("Bottom Students:")
print(df.sort_values('Percentage', ascending=False).tail())




# ==========================================
# FINAL OUTPUT
# ==========================================

# print(df[['Name','Total_marks','Percentage','grade']])

# ==========================================
# Visualization: Graphs
# ==========================================

subject_avg = {
    'Math': df['Math'].mean(),
    'Science': df['Science'].mean(),
    'English': df['English'].mean(),
    'Computer': df['Computer'].mean()
}


plt.figure(figsize=(12,5))
# Bar Chart
plt.subplot(1,2,1)
plt.bar(subject_avg.keys(), subject_avg.values())
plt.title("Average Marks by Subject")

# Pie Chart
plt.subplot(1,2,2)
grade_counts = df['grade'].value_counts()

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct='%1.1f%%'
)
plt.title("Grade Distribution")

plt.savefig("charts/Monthly_sales_from_df.png") #used to save graphes

plt.show()