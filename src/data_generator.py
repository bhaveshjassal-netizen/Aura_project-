import os
import random
import pandas as pd
import numpy as np

# Set random seed for reproducibility
random.seed(42)
np.random.seed(42)

# Career pools containing logical stream mappings, marks expectations, skills, and interests
career_pools = {
    "Software Engineer": {
        "streams": ["PCM"],
        "skills": ["Python", "Java", "C++", "Web Development", "Algorithms", "Database Management (SQL)"],
        "interests": ["Coding", "Technology", "Problem Solving", "Gaming", "Gadgets", "Software Development"],
        "math_range": (75, 100),
        "bio_range": (0, 0),
        "acc_range": (0, 0),
        "min_10th": 65
    },
    "Doctor (MBBS)": {
        "streams": ["PCB"],
        "skills": ["Clinical Diagnostics", "First Aid", "Surgical Knots", "Medical Research", "Patient Care"],
        "interests": ["Healthcare", "Biology", "Human Anatomy", "Diseases", "Helping People", "Medicine"],
        "math_range": (0, 0),
        "bio_range": (80, 100),
        "acc_range": (0, 0),
        "min_10th": 70
    },
    "Chartered Accountant (CA)": {
        "streams": ["Commerce"],
        "skills": ["Tax Auditing", "Excel", "Tally", "Financial Modeling", "Bookkeeping", "GST Compliance"],
        "interests": ["Finance", "Accounting", "Taxation", "Auditing", "Corporate Law", "Stock Market"],
        "math_range": (35, 90), # Commerce can have math
        "bio_range": (0, 0),
        "acc_range": (80, 100),
        "min_10th": 60
    },
    "Psychologist": {
        "streams": ["Arts"],
        "skills": ["Active Listening", "Empathy", "Behavioral Analysis", "Communication", "Conflict Resolution"],
        "interests": ["Human Behavior", "Counseling", "Mental Health", "Philosophy", "Social Work", "Psychology"],
        "math_range": (0, 0),
        "bio_range": (0, 0),
        "acc_range": (0, 0),
        "min_10th": 55
    },
    "Civil Service (IAS/IPS)": {
        "streams": ["PCM", "PCB", "Commerce", "Arts"],
        "skills": ["Analytical Thinking", "Leadership", "Public Speaking", "Report Writing", "Decision Making"],
        "interests": ["History", "Civics", "Public Policy", "Social Service", "Current Affairs", "Governance"],
        "math_range": (0, 95),
        "bio_range": (0, 95),
        "acc_range": (0, 95),
        "min_10th": 75 # IAS aspirants usually have decent 10th scores in mock data logic
    },
    "Data Scientist": {
        "streams": ["PCM"],
        "skills": ["Python", "SQL", "Statistics", "Machine Learning", "Data Visualization", "R Programming"],
        "interests": ["Data Analysis", "Mathematics", "Statistics", "Problem Solving", "Technology", "AI"],
        "math_range": (80, 100),
        "bio_range": (0, 0),
        "acc_range": (0, 0),
        "min_10th": 70
    },
    "Lawyer": {
        "streams": ["Arts", "Commerce"],
        "skills": ["Legal Drafting", "Debating", "Critical Thinking", "Public Speaking", "Negotiation"],
        "interests": ["Law", "Constitution", "Justice", "Politics", "Public Speaking", "Debating"],
        "math_range": (0, 60),
        "bio_range": (0, 0),
        "acc_range": (0, 80),
        "min_10th": 55
    },
    "Graphic/UI-UX Designer": {
        "streams": ["Arts", "PCM"],
        "skills": ["Photoshop", "Illustrator", "Figma", "UI/UX Design", "Sketching", "Wireframing"],
        "interests": ["Design", "Arts", "Creativity", "Photography", "Illustration", "Visual Communication"],
        "math_range": (0, 80),
        "bio_range": (0, 0),
        "acc_range": (0, 0),
        "min_10th": 50
    },
    "Biotechnologist": {
        "streams": ["PCB"],
        "skills": ["Lab Techniques", "PCR", "Gene Sequencing", "Bioinformatics", "Microbiology"],
        "interests": ["Biotechnology", "Genetics", "Microbiology", "Scientific Research", "Biology", "Lab Experiments"],
        "math_range": (0, 0),
        "bio_range": (70, 98),
        "acc_range": (0, 0),
        "min_10th": 60
    },
    "Business Administrator (MBA)": {
        "streams": ["Commerce", "PCM"],
        "skills": ["Leadership", "Excel", "Presentation", "Strategic Planning", "Marketing", "Project Management"],
        "interests": ["Business", "Management", "Startups", "Entrepreneurship", "Marketing", "Corporate Finance"],
        "math_range": (0, 85),
        "bio_range": (0, 0),
        "acc_range": (0, 90),
        "min_10th": 60
    }
}

# All unique skills and interests for background noise or padding
all_skills = list(set([skill for pool in career_pools.values() for skill in pool["skills"]]))
all_interests = list(set([interest for pool in career_pools.values() for interest in pool["interests"]]))

def generate_student_data(num_rows=500):
    rows = []
    careers = list(career_pools.keys())
    
    # We want a relatively balanced dataset, so we distribute careers evenly
    for i in range(num_rows):
        # Determine target career for logical alignment
        target_career = careers[i % len(careers)]
        cfg = career_pools[target_career]
        
        # 10th standard percentage
        tenth_pct = round(random.uniform(cfg["min_10th"], 98.8), 2)
        
        # 12th stream
        stream = random.choice(cfg["streams"])
        
        # Marks generation based on stream and target career
        math_marks = 0
        bio_marks = 0
        acc_marks = 0
        
        # Set marks based on stream constraints
        if stream == "PCM":
            math_marks = random.randint(cfg["math_range"][0], cfg["math_range"][1])
            # If math_range is 0, give standard PCM math mark (e.g. 50-98)
            if math_marks == 0:
                math_marks = random.randint(50, 98)
        elif stream == "PCB":
            bio_marks = random.randint(cfg["bio_range"][0], cfg["bio_range"][1])
            if bio_marks == 0:
                bio_marks = random.randint(50, 98)
        elif stream == "Commerce":
            acc_marks = random.randint(cfg["acc_range"][0], cfg["acc_range"][1])
            if acc_marks == 0:
                acc_marks = random.randint(50, 98)
            # Math is optional in Commerce
            if random.choice([True, False]):
                math_marks = random.randint(cfg["math_range"][0], cfg["math_range"][1])
                if math_marks == 0:
                    math_marks = random.randint(40, 85)
        elif stream == "Arts":
            # Mostly zeros, maybe minor noise marks for optional subjects but let's keep them 0 for simplicity
            pass

        # Skills generation: 2 to 3 career specific skills + 0 to 1 random noise skill
        num_spec_skills = random.randint(2, 3)
        spec_skills = random.sample(cfg["skills"], min(num_spec_skills, len(cfg["skills"])))
        
        num_noise_skills = random.choice([0, 1])
        noise_skills = []
        if num_noise_skills > 0:
            available_noise = [s for s in all_skills if s not in cfg["skills"]]
            noise_skills = random.sample(available_noise, num_noise_skills)
            
        skills_list = list(set(spec_skills + noise_skills))
        skills_str = ", ".join(skills_list)

        # Interests generation: 2 to 3 career specific interests + 0 to 1 random noise interest
        num_spec_ints = random.randint(2, 3)
        spec_ints = random.sample(cfg["interests"], min(num_spec_ints, len(cfg["interests"])))
        
        num_noise_ints = random.choice([0, 1])
        noise_ints = []
        if num_noise_ints > 0:
            available_noise = [i for i in all_interests if i not in cfg["interests"]]
            noise_ints = random.sample(available_noise, num_noise_ints)
            
        interests_list = list(set(spec_ints + noise_ints))
        interests_str = ", ".join(interests_list)
        
        # Inject noise into Recommended Career occasionally (e.g. 5% probability) to simulate noisy survey data
        final_career = target_career
        if random.random() < 0.05:
            # Pick a career that is compatible with the stream
            compatible_careers = [c for c, p in career_pools.items() if stream in p["streams"]]
            if compatible_careers:
                final_career = random.choice(compatible_careers)
        
        rows.append({
            "10th_Percentage": tenth_pct,
            "12th_Stream": stream,
            "12th_Math_Marks": math_marks,
            "12th_Biology_Marks": bio_marks,
            "12th_Accountancy_Marks": acc_marks,
            "Technical_Skills": skills_str,
            "Core_Interests": interests_str,
            "Recommended_Career": final_career
        })
        
    df = pd.DataFrame(rows)
    # Shuffle dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    return df

if __name__ == "__main__":
    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)
    df = generate_student_data(500)
    df.to_csv("data/student_data.csv", index=False)
    print(f"Generated student_data.csv with {len(df)} rows.")
    print(df.head())
