import pandas as pd
import random
import os

# Ensure data directory exists
os.makedirs('d:/QNLP/data', exist_ok=True)

# Sample Data Elements
first_names = ["Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Reyansh", "Ayaan", "Krishna", "Ishaan"]
last_names = ["Sharma", "Verma", "Gupta", "Malhotra", "Bhat", "Saxena", "Mehta", "Joshi", "Singh", "Kumar"]
branches = ["CSE", "IT", "ECE"]
semesters = ["7th See", "8th Sem"]

# Question 2: Understanding
understanding_good = [
    "I understood the core concepts of virtualization and cloud models (IaaS, PaaS, SaaS) very well.",
    "The concept of AWS and Azure services was clear to me.",
    "Good understanding of distributed computing fundamentals.",
]
understanding_bad = [
    "I struggled with the basic architecture of cloud computing.",
    "The difference between private and public cloud is still confusing.",
    "Did not understand hypervisors at all."
]

# Question 3: Interesting
topics_interesting = [
    "Serverless computing using Lambda.",
    "Docker and Kubernetes containerization.",
    "Virtualization techniques.",
    "Cloud security and IAM policies."
]

# Question 4: Difficult
topics_difficult = [
    "MapReduce programming model was very hard.",
    "Setting up the private cloud using OpenStack.",
    "complex networking configurations in VPC.",
    "The pricing models were confusing."
]

# Question 5: Teaching Methodology
teaching_good = [
    "The teaching was excellent and very interactive.",
    "Professor used good slides and videos.",
    "The pace was perfect for beginners.",
]
teaching_bad = [
    "The lectures were too theoretical and boring.",
    "Teacher was moving too fast.",
    "Not enough doubts were cleared in class."
]

# Question 6: Real World Examples
examples_good = [
    "Yes, the Netflix case study was very insightful.",
    "The examples of Uber using hybrid cloud helped a lot.",
    "Real-world demos of deploying a site were great."
]
examples_bad = [
    "No, it was mostly bookish knowledge.",
    "We needed more industry-relevant examples.",
    "The examples were outdated."
]

# Question 7: Labs
labs_good = [
    "Labs were the best part, learned hands-on AWS.",
    "Assignments helped clarify the theory concepts.",
    "Practical sessions were well structured."
]
labs_bad = [
    "Labs were not working half the time.",
    "We did not get enough credits to use AWS console.",
    "Instructions for assignments were unclear."
]

# Question 8: Skills Gained
skills = [
    "Learned how to deploy a MERN app on EC2.",
    "Docker container management.",
    "Setting up S3 buckets and permissions.",
    "Basic Linux commands and SSH."
]

# Question 9: Career Impact
career_good = [
    "This subject is crucial for my goal to become a DevOps engineer.",
    "It opened my eyes to cloud certifications.",
    "Very relevant for placement interviews."
]
career_bad = [
    "Not sure if I will use this in my future job.",
    "I am more interested in AI than cloud.",
    "It was just another subject for me."
]

# Question 10: Suggestions
suggestions_positive = [
    "Keep up the good work!",
    "Maybe add more guest lectures from industry experts.",
    "The course is perfect as is."
]
suggestions_critical = [
    "Please reduce the theory content.",
    "Need more hands-on time in labs.",
    "Update the curriculum to include GCP as well.",
    "Notes should be provided in advance."
]

data = []

# Generate 50 records
for i in range(1, 51):
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    sem_branch = f"{random.choice(semesters)} - {random.choice(branches)}"
    
    # 50-50 split for overall sentiment
    sentiment = random.choice(["Good", "Bad"])
    
    if sentiment == "Good":
        q2 = random.choice(understanding_good)
        q5 = random.choice(teaching_good)
        q6 = random.choice(examples_good)
        q7 = random.choice(labs_good)
        q9 = random.choice(career_good)
        q10 = random.choice(suggestions_positive)
    else:
        q2 = random.choice(understanding_bad)
        q5 = random.choice(teaching_bad)
        q6 = random.choice(examples_bad)
        q7 = random.choice(labs_bad)
        q9 = random.choice(career_bad)
        q10 = random.choice(suggestions_critical)

    q3 = random.choice(topics_interesting)
    q4 = random.choice(topics_difficult)
    q8 = random.choice(skills)
    
    data.append([
        sem_branch,      # 1. Sem & Branch
        q2,              # 2. Understanding
        q3,              # 3. Interesting Topics
        q4,              # 4. Difficult Topics
        q5,              # 5. Teaching Method
        q6,              # 6. Real World Examples
        q7,              # 7. Labs
        q8,              # 8. Practical Skills
        q9,              # 9. Career Impact
        q10              # 10. Suggestions
    ])

columns = [
    "Semester & Branch",
    "Core Concepts Understanding",
    "Interesting Topics",
    "Difficult Topics",
    "Teaching Methodology",
    "Real-world Examples",
    "Labs & Practicals",
    "Practical Skills Gained",
    "Career Impact",
    "Suggestions"
]

# Create DataFrame
df = pd.DataFrame(data, columns=columns)

# Save to CSV
output_path = "d:/QNLP/data/cloud_computing_feedback_detailed.csv"
df.to_csv(output_path, index=False)

print(f"Successfully generated {len(df)} detailed records at {output_path}")
