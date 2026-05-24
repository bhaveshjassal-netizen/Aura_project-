# Metadata and details for each career option in the Indian Education System

def split_tokenizer(text):
    """Custom tokenizer to split comma-separated strings and strip whitespaces."""
    if not isinstance(text, str):
        return []
    return [t.strip() for t in text.split(',')]


CAREER_DETAILS = {
    "Software Engineer": {
        "title": "Software Engineer / Developer",
        "description": "Designs, develops, tests, and maintains software applications, systems, and platforms. Highly in-demand with robust growth across tech giants, startups, and consulting firms.",
        "stream_requirement": "PCM (Physics, Chemistry, Mathematics)",
        "exams": ["JEE Main & Advanced", "BITSAT", "VITEEE", "MHT CET", "SRMJEEE"],
        "colleges": ["IITs (Indian Institutes of Technology)", "NITs (National Institutes of Technology)", "IIITs", "BITS Pilani", "DTU", "COEP"],
        "salary": "₹6,00,000 - ₹18,00,000 LPA (Entry-level average)",
        "roadmap": [
            "Complete 10+2 with Physics, Chemistry, and Mathematics (PCM).",
            "Prepare for and clear engineering entrance exams like JEE Main/Advanced.",
            "Complete a Bachelor's degree (B.Tech / B.E.) in Computer Science, IT, or Software Engineering.",
            "Learn programming languages (Python, Java, C++), data structures, and algorithms.",
            "Build personal projects, contribute to open source, and secure summer internships.",
            "Secure placements through college campus drives or off-campus applications."
        ]
    },
    "Doctor (MBBS)": {
        "title": "Medical Doctor (General Physician / Specialist)",
        "description": "Diagnoses, treats, and helps prevent human diseases, illnesses, and injuries. A highly respected and noble profession dedicated to healthcare and patient wellbeing.",
        "stream_requirement": "PCB (Physics, Chemistry, Biology)",
        "exams": ["NEET-UG (National Eligibility cum Entrance Test)"],
        "colleges": ["AIIMS (All India Institute of Medical Sciences)", "JIPMER Puducherry", "KGMU Lucknow", "MAMC New Delhi", "AFMC Pune"],
        "salary": "₹8,00,000 - ₹15,00,000 LPA (Entry-level junior doctor, increases significantly after PG)",
        "roadmap": [
            "Complete 10+2 with Physics, Chemistry, and Biology (PCB).",
            "Prepare for and qualify the NEET-UG examination with high merit.",
            "Complete an MBBS degree (4.5 years of study + 1 year compulsory rotating internship).",
            "Register with the National Medical Commission (NMC) or State Medical Council.",
            "Optional: Clear NEET-PG to pursue specialization (MD/MS) in surgery, pediatrics, cardiology, etc.",
            "Practice in government hospitals, private healthcare systems, or start an independent clinic."
        ]
    },
    "Chartered Accountant (CA)": {
        "title": "Chartered Accountant (CA)",
        "description": "Advises businesses on financial matters, performs financial auditing, tax consulting, accounting, corporate finance, and ensures compliance with statutory laws.",
        "stream_requirement": "Commerce (though open to any stream)",
        "exams": ["CA Foundation", "CA Intermediate", "CA Final (Conducted by ICAI)"],
        "colleges": ["ICAI (The Institute of Chartered Accountants of India - the sole regulating body)"],
        "salary": "₹7,00,000 - ₹15,00,000 LPA (Increases with experience and multi-attempts factor)",
        "roadmap": [
            "Register with ICAI for the CA Foundation exam after completing 10+2.",
            "Qualify the CA Foundation exam.",
            "Register for and pass the CA Intermediate exam (Group I and Group II).",
            "Complete 2 years of compulsory practical training (Articleship) under a practicing CA.",
            "Complete mandatory Information Technology (ICITSS) training programs.",
            "Appear for and qualify the CA Final exam.",
            "Gain ICAI Membership and practice independently or join corporate financial departments."
        ]
    },
    "Psychologist": {
        "title": "Clinical or Counseling Psychologist",
        "description": "Studies cognitive, emotional, and social processes. Evaluates, diagnoses, and treats mental health disorders, helping individuals improve their emotional well-being.",
        "stream_requirement": "Arts / Humanities (Recommended, but open to other streams)",
        "exams": ["CUET-UG/PG", "Institutional Entrance Exams (TISS, NIMHANS)"],
        "colleges": ["TISS Mumbai", "LSR New Delhi", "NIMHANS Bengaluru", "Christ University Bengaluru", "BHU Varanasi"],
        "salary": "₹3,50,000 - ₹7,00,000 LPA (Increases significantly with private practice and specialization)",
        "roadmap": [
            "Complete 10+2 in Arts/Humanities (with Psychology as a subject if possible).",
            "Complete a Bachelor's degree (B.A. or B.Sc.) in Psychology (3 years).",
            "Earn a Master's degree (M.A. or M.Sc.) in Clinical or Counseling Psychology (2 years).",
            "For Clinical Psychology: Complete an M.Phil in Clinical Psychology from an RCI-recognized institute.",
            "Obtain a license from the Rehabilitation Council of India (RCI) to practice clinically.",
            "Open private practice, work in hospitals, rehabilitation centers, corporate environments, or schools."
        ]
    },
    "Civil Service (IAS/IPS)": {
        "title": "Civil Service (IAS / IPS / IFS Officer)",
        "description": "Advises government departments, implements policy directives, maintains law and order (IPS), and runs district-level administration (IAS) to serve the nation.",
        "stream_requirement": "Any Stream (PCM, PCB, Commerce, Arts)",
        "exams": ["UPSC Civil Services Examination (CSE)"],
        "colleges": ["LBSNAA Mussoorie (Training academy post-selection), SVPNPA Hyderabad (IPS training)"],
        "salary": "₹6,72,000 LPA (Basic Pay + HRA, DA, official quarters, transport, and lifetime pensions)",
        "roadmap": [
            "Complete 10+2 in any stream of choice.",
            "Complete a Bachelor's degree (Graduation) in any discipline (B.A., B.Sc., B.Com, B.Tech, MBBS).",
            "Must be at least 21 years old to apply.",
            "Prepare for and clear the highly competitive UPSC Civil Services Examination (three stages: Prelims, Mains, and Personality Interview).",
            "Based on final rank and preferences, get allocated to services like IAS, IPS, IFS, or IRS.",
            "Complete officer training (e.g., at LBSNAA) and begin public administration duties."
        ]
    },
    "Data Scientist": {
        "title": "Data Scientist / AI Engineer",
        "description": "Analyzes complex datasets using statistics, machine learning, and programming. Extracts insights to drive strategic business decisions and builds AI predictive systems.",
        "stream_requirement": "PCM (Physics, Chemistry, Mathematics)",
        "exams": ["JEE Main & Advanced", "GATE (for post-graduate study)", "CUET (for statistics degrees)"],
        "colleges": ["IITs", "ISI (Indian Statistical Institute)", "IIITs", "BITS Pilani", "CMI (Chennai Mathematical Institute)"],
        "salary": "₹7,50,000 - ₹20,00,000 LPA (Entry-level average, highly rewarding)",
        "roadmap": [
            "Complete 10+2 with Mathematics and Physics (PCM).",
            "Pursue a Bachelor's degree (B.Tech, B.Sc., or B.Stat) in Computer Science, Statistics, Mathematics, or Data Science.",
            "Master key languages: Python, SQL, and R.",
            "Learn core concepts: probability, statistics, regression, machine learning, and data visualization.",
            "Learn database tools, cloud computing, and big data technologies (Spark, Hadoop).",
            "Build a strong portfolio on GitHub/Kaggle and seek out industrial data science internships."
        ]
    },
    "Lawyer": {
        "title": "Legal Practitioner / Corporate Lawyer / Advocate",
        "description": "Represents clients in court, drafts legal contracts, advises businesses on legal compliance, and helps resolve disputes. Careers range from corporate law firms to litigation.",
        "stream_requirement": "Arts / Commerce (Open to all streams)",
        "exams": ["CLAT (Common Law Admission Test)", "AILET", "LSAT India", "MH CET Law"],
        "colleges": ["NLSIU Bengaluru", "NALSAR Hyderabad", "NUJS Kolkata", "NLU Delhi", "Symbiosis Law School Pune"],
        "salary": "₹5,00,000 - ₹16,00,000 LPA (Corporate law firms pay much higher starting salaries)",
        "roadmap": [
            "Complete 10+2 in any stream (Arts or Commerce is helpful).",
            "Prepare for and pass the CLAT or other national law entrance exams.",
            "Enroll in an integrated 5-year dual degree (B.A. LL.B / B.B.A. LL.B / B.Com LL.B).",
            "Alternative: Complete graduation in any field, then enroll in a 3-year LL.B program.",
            "Participate in moot court competitions, legal aid clinics, and intern at law firms or under senior advocates.",
            "Clear the All India Bar Examination (AIBE) conducted by the Bar Council of India to obtain practice license.",
            "Practice litigation, join a corporate firm, or prepare for Judicial Services exams."
        ]
    },
    "Graphic/UI-UX Designer": {
        "title": "Graphic & UI/UX Designer",
        "description": "Creates visual assets (graphic design) and designs user interfaces and digital experiences (UI/UX) for websites, mobile applications, and products, focusing on usability.",
        "stream_requirement": "Arts / Humanities (Recommended, open to all)",
        "exams": ["UCEED", "NID DAT", "NIFT Entrance Exam", "CEED (for Post-Graduation)"],
        "colleges": ["NID (National Institute of Design)", "IIT Bombay (IDC)", "IIT Guwahati (DoD)", "NIFT", "Srishti Institute Bengaluru"],
        "salary": "₹4,50,000 - ₹10,00,000 LPA (Strong upward trajectory based on portfolio)",
        "roadmap": [
            "Complete 10+2 in any stream (Arts/Humanities is highly beneficial).",
            "Clear entrance exams like UCEED or NID DAT.",
            "Pursue a Bachelor of Design (B.Des) or BFA (Bachelor of Fine Arts) in Interaction Design, Communication Design, or Graphic Design.",
            "Master industry tools: Figma, Adobe Creative Suite (Photoshop, Illustrator, After Effects).",
            "Learn user research, wireframing, prototyping, and fundamental design principles (color theory, typography).",
            "Build a portfolio showcasing design projects, case studies, and user-centric problem-solving."
        ]
    },
    "Biotechnologist": {
        "title": "Biotechnologist / Research Scientist",
        "description": "Applies biological systems, organisms, or derivatives to develop products like drugs, vaccines, genetically modified crops, and biofuels. Operates at the intersection of biology and tech.",
        "stream_requirement": "PCB (Physics, Chemistry, Biology)",
        "exams": ["CUET-UG/PG", "GAT-B", "JEE (for B.Tech Biotechnology)"],
        "colleges": ["IITs (Biotechnology departments)", "DTU", "JNU New Delhi", "BHU Varanasi", "DU New Delhi"],
        "salary": "₹4,00,000 - ₹8,00,000 LPA (Higher salaries in R&D or after completing PhD abroad)",
        "roadmap": [
            "Complete 10+2 with Physics, Chemistry, and Biology (PCB) or PCMB.",
            "Pursue a Bachelor's degree: B.Sc. in Biotechnology / Microbiology or B.Tech in Biotechnology.",
            "Develop laboratory skills: PCR, gel electrophoresis, cell culture, and chromatography.",
            "Learn basics of bioinformatics, data analysis, and programming.",
            "Pursue a Master's degree (M.Sc. or M.Tech) to gain specialized research training.",
            "Work in pharmaceutical R&D, agricultural biotech firms, clinical research organizations, or pursue a PhD."
        ]
    },
    "Business Administrator (MBA)": {
        "title": "Business Administrator / Management Consultant / Product Manager",
        "description": "Leads business operations, strategy, project teams, marketing campaigns, or product directions. Focuses on leadership, problem-solving, and driving organizational growth.",
        "stream_requirement": "Commerce / PCM / Any Stream",
        "exams": ["CAT (Common Admission Test)", "XAT", "NMAT", "SNAP", "IPMAT (for 5-year Integrated Program)"],
        "colleges": ["IIMs (Indian Institutes of Management)", "FMS Delhi", "XLRI Jamshedpur", "SPJIMR Mumbai", "IIT Bombay (SJMSoM)"],
        "salary": "₹8,00,000 - ₹25,00,000 LPA (Highly dependent on institute tier; Tier 1 MBA is highly lucrative)",
        "roadmap": [
            "Complete 10+2 in any stream (Commerce or PCM is highly relevant).",
            "Direct route: Clear IPMAT exam after 12th for a 5-year Integrated Program in Management (IPM) at IIMs.",
            "Standard route: Complete a Bachelor's degree (B.Com, BBA, B.Tech, B.Sc) in any discipline.",
            "Gain 1-3 years of work experience (preferred but not mandatory for Indian MBA).",
            "Prepare for and clear the CAT or other MBA entrance examinations.",
            "Complete a 2-year Post Graduate Diploma/Degree in Management (PGDM/MBA).",
            "Enter management consulting, investment banking, corporate strategy, marketing, or operations."
        ]
    }
}
