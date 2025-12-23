import pandas as pd
import random

# Configuration
num_rows = 1000
departments = ['Engineering', 'Sales', 'Marketing', 'Customer Success', 'HR', 'Legal']
positive_feedback = [
    "The team is doing an amazing job!", "Love the new product features.", 
    "Management is very transparent and helpful.", "Great work-life balance here.",
    "The onboarding process was seamless.", "Incredible growth opportunities."
]
negative_feedback = [
    "I'm feeling very burnt out lately.", "Communication is quite poor in our team.",
    "The tools we use are outdated and slow.", "Hard to get a promotion here.",
    "Meetings are taking up too much of my day.", "Management doesn't seem to listen."
]
neutral_feedback = [
    "The office temperature is okay.", "Looking forward to the weekend.",
    "The new policy is being implemented.", "Just finished my daily tasks.",
    "The cafeteria food is average.", "Standard weekly sync completed."
]

data = []
for _ in range(num_rows):
    category = random.choice(["Positive", "Negative", "Neutral"])
    if category == "Positive":
        text = random.choice(positive_feedback)
    elif category == "Negative":
        text = random.choice(negative_feedback)
    else:
        text = random.choice(neutral_feedback)
        
    data.append({
        "Employee_ID": f"EMP{random.randint(1000, 9999)}",
        "Department": random.choice(departments),
        "Feedback_Text": text,
        "Years_at_Company": random.randint(1, 10)
    })

df = pd.DataFrame(data)
df.to_csv("large_feedback.csv", index=False)
print("✅ Created 'large_feedback.csv' with 1,000 rows!")