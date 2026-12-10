
import requests
import pandas as pd
import matplotlib.pyplot as plt

base_url = "https://databasesample.com/mock/academic-activity-insights/grades"

records = []
page = 1
limit = 100

while True:
    params = {
        "_expand": "student",
        "_page": page,
        "_limit": limit
    }

    response = requests.get(base_url, params=params, timeout=20)
    response.raise_for_status()

    data = response.json()

    if not data:
        break

    records.extend(data)
    page += 1

print("API data retrieved successfully!")

rows = []

for item in records:
    student = item.get("student") or {}

    rows.append({
        "student_id": item.get("student_id"),
        "student_name": (
            student.get("first_name", "") + " " +
            student.get("last_name", "")
        ).strip(),
        "grade_point": item.get("grade_point")
    })

df = pd.DataFrame(rows)

df["grade_point"] = pd.to_numeric(
    df["grade_point"], errors="coerce"
)

df = df.dropna(subset=["student_name", "grade_point"])
df = df[df["grade_point"].between(0, 4)]

average = df["grade_point"].mean()

print("\nTotal API records:", len(records))
print("Valid records:", len(df))
print("Average Grade Point:", round(average, 2))

plt.figure(figsize=(24, 8))

plt.bar(
    range(len(df)),
    df["grade_point"]
)

plt.axhline(
    average,
    linestyle="--",
    label=f"Average: {average:.2f}"
)

plt.xlabel("Grade Record Number")
plt.ylabel("Grade Point (0-4)")
plt.title("Student Academic Performance - All Records")

plt.legend()
plt.tight_layout()

plt.savefig("student_scores.png", dpi=150)
plt.show()
