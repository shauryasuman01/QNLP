import pandas as pd
import random
import os

# Ensure data directory exists
os.makedirs('d:/QNLP/data', exist_ok=True)

# Sample Data Elements
first_names = ["Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Reyansh", "Ayaan", "Krishna", "Ishaan",
               "Diya", "Saanvi", "Ananya", "Aadhya", "Pari", "Mira", "Riya", "Kavya", "Anika", "Saanvi"]
last_names = ["Sharma", "Verma", "Gupta", "Malhotra", "Bhat", "Saxena", "Mehta", "Joshi", "Singh", "Kumar",
              "Patel", "Reddy", "Nair", "Rao", "Iyer", "Mishra", "Pandey", "Deshmukh", "Chopra", "Kapoor"]

courses = ["B.Tech CS", "B.Tech IT", "B.Tech ECE", "B.Sc CS", "MCA", "M.Tech"]

positive_feedbacks = [
    "The course curriculum is well-updated and industry-relevant.",
    "Faculty members are extremely supportive and knowledgeable.",
    "The lab infrastructure is state-of-the-art.",
    "I really enjoyed the quantum computing workshops.",
    "Campus placement support is excellent.",
    "Library facilities are great, lots of digital resources.",
    "The canteen food is delicious and affordable.",
    "Great environment for learning and extra-curriculars.",
    "The hostel facilities are clean and well-maintained.",
    "Admin staff is very helpful with paperwork."
]

negative_feedbacks = [
    "The syllabus is outdated and needs revision.",
    "Some professors just read from the slides.",
    "Lab computers are slow and old.",
    "Wi-Fi connectivity on campus is very poor.",
    "Canteen hygiene is questionable.",
    "Library hours should be extended during exams.",
    "Not enough practical exposure in the core subjects.",
    "Exam scheduling is very chaotic.",
    "Washrooms are not cleaned regularly.",
    "Too much focus on theory, less on coding."
]

neutral_feedbacks = [
    "The college is okay, but could be better.",
    "Average experience, satisfied with some aspects.",
    "Transport facility is good but expensive.",
    "Sports facilities are decent but need maintenance.",
    "Mixed feelings about the teaching methodology.",
    "It's an average college, nothing special.",
    "Events are good but distract from studies.",
    "Maintenance is average.",
    "Good for placements but campus life is dull.",
    "Satisfactory infrastructure."
]

data = []

# Generate 100 records
for i in range(1, 101):
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    roll_no = f"2023{str(i).zfill(3)}"
    course = random.choice(courses)
    
    # Weighted random choice: 40% Positive, 40% Negative, 20% Neutral to ensure "Mixed" feel
    feedback_type = random.choices(["Positive", "Negative", "Neutral"], weights=[0.4, 0.4, 0.2])[0]
    
    if feedback_type == "Positive":
        feedback = random.choice(positive_feedbacks)
    elif feedback_type == "Negative":
        feedback = random.choice(negative_feedbacks)
    else:
        feedback = random.choice(neutral_feedbacks)
        
    data.append([name, roll_no, course, feedback])

# Create DataFrame
df = pd.DataFrame(data, columns=["Name", "RollNo", "Course", "Feedback"])

# Save to CSV
output_path = "d:/QNLP/data/sample_feedback.csv"
df.to_csv(output_path, index=False)

print(f"Successfully generated {len(df)} feedback records at {output_path}")
