import pandas as pd

# 📂 Step 1: Load data
data = pd.read_excel("students.xlsx")

# 🧹 Step 1.5: Clean Data (Handle any missing grades)
# Replaces empty cells with 0 so our math doesn't break
data.fillna(0, inplace=True)

# 🧮 Step 2: Calculate Total and Average
data["Total"] = data[["Math", "English", "Science"]].sum(axis=1)
data["Average"] = data["Total"] / 3

# 🏆 Step 3: Assign Grades
def get_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 50:
        return "B"
    else:
        return "Fail"

data["Grade"] = data["Average"].apply(get_grade)

# 📊 Step 4: Analysis
topper = data.loc[data["Total"].idxmax()]
lowest = data.loc[data["Total"].idxmin()]

pass_count = len(data[data["Grade"] != "Fail"])
fail_count = len(data[data["Grade"] == "Fail"])

# 📈 Step 4.5: Subject-wise Averages
math_avg = data["Math"].mean()
eng_avg = data["English"].mean()
sci_avg = data["Science"].mean()

# 🖥️ Step 5: Output
print("\n📋 Student Results:\n")
print(data.to_string(index=False)) # Added to_string to hide the index numbers for a cleaner look

print("\n🏆 Topper:")
print(f"{topper['Name']} - {topper['Total']} marks")

print("\n📉 Lowest Scorer:")
print(f"{lowest['Name']} - {lowest['Total']} marks")

print("\n📈 Class Subject Averages:")
print(f"Math: {math_avg:.1f} | English: {eng_avg:.1f} | Science: {sci_avg:.1f}")

print("\n📊 Summary:")
print("Total Students:", len(data))
print("Passed:", pass_count)
print("Failed:", fail_count)

# 💾 Step 6: Save result to new file
data.to_csv("results_output.csv", index=False)