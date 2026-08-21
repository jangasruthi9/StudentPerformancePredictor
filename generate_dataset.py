import pandas as pd
import numpy as np

# Make results reproducible
np.random.seed(42)

# Number of students
num_students = 500

# Generate student data
study_hours = np.random.uniform(1, 10, num_students)
attendance = np.random.uniform(50, 100, num_students)
previous_score = np.random.uniform(40, 95, num_students)
assignments_completed = np.random.randint(2, 11, num_students)
sleep_hours = np.random.uniform(4, 9, num_students)

# Calculate final score using realistic relationships
final_score = (
    study_hours * 3.5
    + attendance * 0.25
    + previous_score * 0.35
    + assignments_completed * 1.5
    + sleep_hours * 1.2
    + np.random.normal(0, 3, num_students)
)

# Keep scores between 0 and 100
final_score = np.clip(final_score, 0, 100)

# Create DataFrame
data = pd.DataFrame({
    "study_hours": study_hours.round(2),
    "attendance": attendance.round(2),
    "previous_score": previous_score.round(2),
    "assignments_completed": assignments_completed,
    "sleep_hours": sleep_hours.round(2),
    "final_score": final_score.round(2)
})

# Save dataset
data.to_csv("student_data.csv", index=False)

print("Dataset created successfully!")
print(f"Total students: {len(data)}")
print("\nFirst 5 records:")
print(data.head())