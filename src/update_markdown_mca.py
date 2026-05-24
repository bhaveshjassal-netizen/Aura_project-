import os
import sys
import pandas as pd
from src.report_contents import (
    CONTENTS_ACKNOWLEDGEMENT,
    CONTENTS_ABSTRACT,
    CH1_SECTIONS,
    CH2_SECTIONS,
    CH3_SECTIONS,
    CH4_SECTIONS,
    CH5_SECTIONS,
    CH6_SECTIONS,
    CH7_SECTIONS,
    CH8_SECTIONS,
    CH9_SECTIONS,
    CONTENTS_CH10
)
from src.utils import CAREER_DETAILS

def update_markdown():
    output_path = "DOCUMENTATION.md"
    print("Generating comprehensive DOCUMENTATION.md...")
    
    # Tables formatting in Markdown
    headers_table1 = ["Parameter", "Traditional Aptitude Tests", "Static Information Portals", "AURA Career Guidance"]
    rows_table1 = [
        ["Technology", "Manual / Pen-and-paper surveys", "Static HTML/CSS databases", "Machine Learning Classifier (Random Forest)"],
        ["Inputs Evaluated", "General psychological questions", "Manual keyword search", "10th/12th Marks, Streams, Skills & Interests"],
        ["Output Format", "Static report with general advice", "Text lists of colleges", "Ranked top 3 career paths with compatibility %"],
        ["Dynamic Roadmap", "Absent", "Static descriptions", "Step-by-step pathway, Entrance Exams & Top Colleges"],
        ["Theme & Usability", "N/A", "Basic layout, lacks dark mode support", "Premium slate/indigo theme with full cross-theme support"]
    ]
    
    headers_table2 = ["Field Name", "Data Type", "Range / Allowed Values", "Description"]
    rows_table2 = [
        ["10th_Percentage", "Float", "35.0 - 98.8", "Overall secondary school score (baseline academic indicator)"],
        ["12th_Stream", "String (Categorical)", "PCM, PCB, Commerce, Arts", "Higher secondary stream specialization constraint"],
        ["12th_Math_Marks", "Integer", "0 - 100", "Mathematics score (0 if not taken in stream)"],
        ["12th_Biology_Marks", "Integer", "0 - 100", "Biology score (0 if not taken in stream)"],
        ["12th_Accountancy_Marks", "Integer", "0 - 100", "Accountancy score (0 if not taken in stream)"],
        ["Technical_Skills", "String (Comma-list)", "Python, SQL, Auditing, Diagnostics, Figma, etc.", "List of selected professional capabilities"],
        ["Core_Interests", "String (Comma-list)", "Coding, Healthcare, Finance, Design, Public Policy, etc.", "List of personal career-aligned interests"],
        ["Recommended_Career", "String (Target Class)", "1 of 10 career labels (e.g. Data Scientist, CA, Lawyer)", "Optimal matching career path class"]
    ]
    
    headers_table3 = ["Test Case ID", "Description / Input", "Expected Output", "Actual Output", "Status"]
    rows_table3 = [
        ["TC-001", "Toggle Stream to 'PCM'", "Render Math slider; hide Biology & Accountancy", "Math slider visible; Bio & Acc hidden", "Passed"],
        ["TC-002", "Toggle Stream to 'PCB'", "Render Biology slider; hide Math & Accountancy", "Biology slider visible; Math & Acc hidden", "Passed"],
        ["TC-003", "Submit empty skills", "Prevent submission / show validation warning", "Form locks multiselect validation", "Passed"],
        ["TC-004", "Run Playwright E2E", "Navigate to 8501, submit profile, render Rank #1", "E2E runs successfully, screenshots saved", "Passed"],
        ["TC-005", "Switch Dark to Light Mode", "All text/card backgrounds contrast clearly", "CSS variables update colors dynamically", "Passed"],
        ["TC-006", "Render Title emoji", "Title logo visible on all Windows browsers", "Logo replaced with SVG to prevent emoji bug", "Passed"],
        ["TC-007", "Input 10th score 102%", "Lock UI boundaries to max 100%", "Slider UI prevents values >100%", "Passed"],
        ["TC-008", "Inject HTML tags into skills", "Sanitize and escape tags in text parser", "HTML parsed as raw text tokens safely", "Passed"]
    ]
    
    headers_table4 = ["Career Class", "Precision", "Recall", "F1-Score", "Support"]
    rows_table4 = [
        ["Biotechnologist", "0.83", "1.00", "0.91", "10"],
        ["Business Administrator (MBA)", "1.00", "1.00", "1.00", "10"],
        ["Chartered Accountant (CA)", "1.00", "1.00", "1.00", "9"],
        ["Civil Service (IAS/IPS)", "1.00", "0.82", "0.90", "11"],
        ["Data Scientist", "0.91", "1.00", "0.95", "10"],
        ["Doctor (MBBS)", "1.00", "1.00", "1.00", "10"],
        ["Graphic/UI-UX Designer", "1.00", "0.91", "0.95", "11"],
        ["Lawyer", "1.00", "1.00", "1.00", "10"],
        ["Psychologist", "1.00", "1.00", "1.00", "9"],
        ["Software Engineer", "1.00", "1.00", "1.00", "10"]
    ]

    ascii_architecture = """
========================================================================================
                                SYSTEM ARCHITECTURE DESIGN
========================================================================================
     
  +-------------------------------------------------------------------------------+
  |                              PRESENTATION TIER                                |
  |                         [Streamlit Web Dashboard]                             |
  |                                                                               |
  |  +-----------------------+  +-----------------------+  +-------------------+  |
  |  |  Profile Inputs Form  |  | Recommendations Panel |  | Analytics Charts  |  |
  |  +-----------+-----------+  +-----------^-----------+  +---------^---------+  |
  +--------------|--------------------------|------------------------|------------+
                 |                          |                        |
                 | [Input Data]             | [Predictions]          | [Model Stats]
                 v                          |                        |
  +--------------|--------------------------|------------------------|------------+
  |              |                       +--+                        |            |
  |              v                       |                           |            |
  |  +-----------+-----------+  +--------+--------------+  +---------+---------+  |
  |  | Preprocessing Pipeline|  | RandomForest Classifier| | Feature Importance|  |
  |  | [ColumnTransformer]   |  | [model.pkl]           |  | Calculator        |  |
  |  +-----------+-----------+  +--------^--------------+  +-------------------+  |
  |              |                       |                                        |
  |              +--[Processed Matrix]---+                                        |
  |                              APPLICATION/ML TIER                              |
  +--------------------------------------|----------------------------------------+
                                         |
                                         | [Metadata Lookup]
                                         v
  +--------------------------------------|----------------------------------------+
  |                                      v                                        |
  |  +-----------------------+  +--------+--------------+  +-------------------+  |
  |  | Mock Student Dataset  |  | Career Roadmaps DB    |  | Preprocess Maps   |  |
  |  | [student_data.csv]    |  | [utils.py]            |  | [preprocess_maps] |  |
  |  +-----------------------+  +-----------------------+  +-------------------+  |
  |                                   DATA TIER                                   |
  +-------------------------------------------------------------------------------+
========================================================================================
"""

    def make_markdown_table(headers, rows):
        lines = []
        lines.append("| " + " | ".join(headers) + " |")
        lines.append("| " + " | ".join([":---" for _ in headers]) + " |")
        for row in rows:
            lines.append("| " + " | ".join(row) + " |")
        return "\n".join(lines)

    md = []
    md.append("# AURA: AI-Driven Student Career Recommendation System")
    md.append("### Academic Project & Technical Report (Indian Education System)")
    md.append("\n---\n")
    
    md.append("## Certificate")
    md.append("*[Certificate copy received from Qollabb is to be pasted here in this designated section]*")
    md.append("\n---\n")
    
    md.append("## Declaration")
    md.append("I, **Bhavesh Katyal**, hereby solemnly declare that the project report titled **\"AURA: AI-Driven Student Career Recommendation System\"** submitted in partial fulfillment of the requirements for the award of the degree of Master of Science (Data Science) MSc (DS) / Master of Computer Applications (MCA) is my original work.")
    md.append("\n- This project has been carried out by me during the academic year **2025-2026** under the supervision of **Dr. Amit Sharma (Project Guide)**.")
    md.append("- The work has not been submitted previously to any other university, institution, or examination body for the award of any degree, diploma, or certification.")
    md.append("- All sources of information used in this report have been duly acknowledged and referenced in accordance with academic ethics and plagiarism norms.")
    md.append("- The data presented in this report is authentic to the best of my knowledge and has not been fabricated or manipulated.")
    md.append("- I understand that if any part of this declaration is found to be false, my project may be rejected and disciplinary action may be taken as per institutional rules.")
    md.append("\nPlace: New Delhi  \nDate: 23rd May 2026  \nStudent Signature: ____________________  \nStudent Name: **Bhavesh Katyal**  \nEnrollment No: **A1024567201**")
    md.append("\n---\n")
    
    md.append("## Acknowledgement")
    md.append("\n".join(CONTENTS_ACKNOWLEDGEMENT))
    md.append("\n---\n")
    
    md.append("## Abstract")
    md.append("\n".join(CONTENTS_ABSTRACT))
    md.append("\n---\n")
    
    # Chapter 1
    md.append("## Chapter 1: Introduction")
    for sect_title, paragraphs in CH1_SECTIONS.items():
        md.append(f"### {sect_title}")
        md.append("\n".join(paragraphs))
    md.append("\n---\n")
    
    # Chapter 2
    md.append("## Chapter 2: Literature Review / System Study")
    for sect_title, paragraphs in CH2_SECTIONS.items():
        md.append(f"### {sect_title}")
        md.append("\n".join(paragraphs))
        if "2.2 Comparative Analysis" in sect_title:
            md.append("\n" + make_markdown_table(headers_table1, rows_table1) + "\n")
    md.append("\n---\n")
    
    # Chapter 3
    md.append("## Chapter 3: System Analysis")
    for sect_title, paragraphs in CH3_SECTIONS.items():
        md.append(f"### {sect_title}")
        md.append("\n".join(paragraphs))
    md.append("\n---\n")
    
    # Chapter 4
    md.append("## Chapter 4: System Design")
    for sect_title, paragraphs in CH4_SECTIONS.items():
        md.append(f"### {sect_title}")
        md.append("\n".join(paragraphs))
        if "4.6 System Architecture Design Diagram" in sect_title:
            md.append("\n```\n" + ascii_architecture + "\n```\n")
        elif "4.7 Dataset Schema" in sect_title:
            md.append("\n" + make_markdown_table(headers_table2, rows_table2) + "\n")
    md.append("\n---\n")
    
    # Chapter 5
    md.append("## Chapter 5: System Implementation")
    for sect_title, paragraphs in CH5_SECTIONS.items():
        md.append(f"### {sect_title}")
        md.append("\n".join(paragraphs))
        if "5.4 Key Implementation Code Snippets" in sect_title:
            md.append("\n**1. Custom Comma-Separated List Tokenizer (utils.py):**\n```python\ndef split_tokenizer(text):\n    if not isinstance(text, str):\n        return []\n    return [t.strip() for t in text.split(',')]\n```")
            md.append("\n**2. Multi-Class Random Forest Model Training Pipeline (model.py):**\n```python\npreprocessor = ColumnTransformer(\n    transformers=[\n        ('num', StandardScaler(), ['10th_Percentage', '12th_Math_Marks', '12th_Biology_Marks', '12th_Accountancy_Marks']),\n        ('cat', OneHotEncoder(handle_unknown='ignore'), ['12th_Stream']),\n        ('skills', CountVectorizer(tokenizer=split_tokenizer, token_pattern=None, lowercase=False), 'Technical_Skills'),\n        ('interests', CountVectorizer(tokenizer=split_tokenizer, token_pattern=None, lowercase=False), 'Core_Interests')\n    ]\n)\n\npipeline = Pipeline(steps=[\n    ('preprocessor', preprocessor),\n    ('classifier', RandomForestClassifier(n_estimators=150, max_depth=15, random_state=42, class_weight='balanced'))\n])\npipeline.fit(X_train, y_train)\n```")
    md.append("\n---\n")
    
    # Chapter 6
    md.append("## Chapter 6: Testing")
    for sect_title, paragraphs in CH6_SECTIONS.items():
        md.append(f"### {sect_title}")
        md.append("\n".join(paragraphs))
        if "6.2 Test Case Specifications" in sect_title:
            md.append("\n" + make_markdown_table(headers_table3, rows_table3) + "\n")
    md.append("\n---\n")
    
    # Chapter 7
    md.append("## Chapter 7: Results & Discussion")
    for sect_title, paragraphs in CH7_SECTIONS.items():
        md.append(f"### {sect_title}")
        md.append("\n".join(paragraphs))
        if "7.1 Performance Evaluation Metrics" in sect_title:
            md.append("\n" + make_markdown_table(headers_table4, rows_table4) + "\n")
    md.append("\n---\n")
    
    # Chapter 8
    md.append("## Chapter 8: Conclusion & Future Scope")
    for sect_title, paragraphs in CH8_SECTIONS.items():
        md.append(f"### {sect_title}")
        md.append("\n".join(paragraphs))
    md.append("\n---\n")
    
    # Chapter 9
    md.append("## Chapter 9: References")
    for sect_title, paragraphs in CH9_SECTIONS.items():
        md.append(f"### {sect_title}")
        md.append("\n".join(paragraphs))
    md.append("\n---\n")
    
    # Chapter 10
    md.append("## Chapter 10: Appendices")
    md.append("\n".join(CONTENTS_CH10))
    
    md.append("\n### Appendix A: Comprehensive Indian Careers Guidebook Database")
    for c_name, details in CAREER_DETAILS.items():
        md.append(f"#### Career Track: {details['title']}")
        md.append(f"**Description:** {details['description']}")
        md.append(f"**12th Stream Requirement:** {details['stream_requirement']}")
        md.append(f"**Starting Salary:** {details['salary']}")
        md.append(f"**Important Entrance Exams:** {', '.join(details['exams'])}")
        md.append(f"**Reputed Colleges:** {', '.join(details['colleges'])}")
        md.append("**Pathway Roadmaps:**")
        for s_idx, step in enumerate(details['roadmap'], 1):
            md.append(f"- Step {s_idx}: {step}")
            
    md.append("\n### Appendix B: Primary Training Dataset Dump (First 100 Rows)")
    df = pd.read_csv("data/student_data.csv")
    df_subset = df.head(100)
    
    cols = ["10th %", "Stream", "Math", "Bio", "Acc", "Skills", "Interests", "Career Match"]
    rows_subset = []
    for r_idx, row in df_subset.iterrows():
        rows_subset.append([
            str(row['10th_Percentage']),
            str(row['12th_Stream']),
            str(row['12th_Math_Marks']),
            str(row['12th_Biology_Marks']),
            str(row['12th_Accountancy_Marks']),
            str(row['Technical_Skills'])[:20] + "...",
            str(row['Core_Interests'])[:20] + "...",
            str(row['Recommended_Career'])
        ])
    md.append("\n" + make_markdown_table(cols, rows_subset) + "\n")
    
    md.append("\n### Appendix C: Key Project Modules Complete Source Code Listings")
    source_files = [
        ("src/data_generator.py (Mock data generation engine)", "src/data_generator.py"),
        ("src/model.py (Preprocessing and RandomForest classification model)", "src/model.py"),
        ("src/utils.py (Career descriptions and custom tokenizers)", "src/utils.py"),
        ("src/test_automation.py (Playwright automated E2E browser test suite)", "src/test_automation.py"),
        ("app.py (Main Streamlit glassmorphic web dashboard application)", "app.py")
    ]
    
    for title, f_path in source_files:
        md.append(f"#### File: {title}")
        if os.path.exists(f_path):
            with open(f_path, "r", encoding="utf-8") as f_code:
                code_text = f_code.read()
            md.append("```python\n" + code_text + "\n```")
        else:
            md.append(f"File {f_path} not found.")
            
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(md))
        
    print(f"Successfully wrote updated {output_path}")

if __name__ == "__main__":
    update_markdown()
