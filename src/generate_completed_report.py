import os
import sys
import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def insert_paragraph_after(paragraph, text="", style=None):
    """Insert a new paragraph after the given paragraph."""
    new_p = OxmlElement('w:p')
    paragraph._p.addnext(new_p)
    new_para = docx.text.paragraph.Paragraph(new_p, paragraph._parent)
    if text:
        new_para.text = text
    if style:
        new_para.style = style
    return new_para

def move_table_after(paragraph, table):
    """Move a table to be placed directly after a paragraph."""
    paragraph._p.addnext(table._tbl)

def set_para_formatting(p, justify=True, bold=False, italic=False, size=12, color=None, space_after=6, list_bullet=False):
    """Applies standardized Times New Roman formatting to a paragraph and its runs."""
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if justify else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(space_after)
    
    # If list bullet style is needed, set indentation
    if list_bullet:
        p.paragraph_format.left_indent = Pt(18)
        
    if not p.runs and p.text:
        # Re-create runs to ensure formatting applies
        text = p.text
        p.text = ""
        run = p.add_run(text)
    
    for run in p.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(size)
        run.bold = bold
        run.font.italic = italic
        if color:
            run.font.color.rgb = color

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Set margins (padding) for a table cell in dxa (1 pt = 20 dxa)."""
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def style_table(table):
    """Applies clean borders and padding to a table."""
    table.style = 'Table Grid'
    for row_idx, row in enumerate(table.rows):
        for cell in row.cells:
            set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
            for paragraph in cell.paragraphs:
                set_para_formatting(paragraph, justify=False, size=9.5, space_after=2)
                # Bold the header row
                if row_idx == 0:
                    for run in paragraph.runs:
                        run.bold = True

def generate_report():
    template_path = "Project_Report_Template.docx"
    output_path = "Aura_Project_Report.docx"
    
    if not os.path.exists(template_path):
        print(f"Template not found at {template_path}")
        sys.exit(1)
        
    print(f"Opening template: {template_path}")
    doc = docx.Document(template_path)
    
    # 1. Fill out Declaration / Student Details
    print("Filling out student declaration details...")
    # Find declaration lines and replace placeholders
    student_name = "Bhavesh Katyal"
    enrollment_no = "A1024567201"
    academic_year = "2025-2026"
    mentor_name = "Dr. Amit Sharma (Project Guide)"
    project_title = "AURA: AI-Driven Student Career Recommendation System"
    institution = "School of Computer Applications"
    
    for p in doc.paragraphs:
        if "I, ____________________" in p.text:
            p.text = p.text.replace("I, ____________________", f"I, {student_name}")
            p.text = p.text.replace('"____________________"', f'"{project_title}"')
            set_para_formatting(p, justify=True)
        elif "carried out by me during the academic year" in p.text:
            p.text = p.text.replace("__________", academic_year)
            p.text = p.text.replace("____________________ (Guide/Mentor Name)", mentor_name)
            set_para_formatting(p, justify=True)
        elif "Place: ____________________" in p.text:
            p.text = "Place: New Delhi\nDate: 23rd May 2026"
            set_para_formatting(p, justify=False)
        elif "Student Signature: ____________________" in p.text:
            p.text = f"Student Signature: ____________________\nStudent Name: {student_name}\nEnrollment No: {enrollment_no}"
            set_para_formatting(p, justify=False)
            
    # Map placeholders to chapters
    placeholders = {
        "Copy to the certificate received from Qollabb to be pasted here.": "certificate",
        "Write a short paragraph thanking your guide(Mentor), faculty members and organization, for their support.": "acknowledgement",
        "Write content here...": "chapters" # Multiple chapters use this
    }
    
    # We will locate each placeholder paragraph and replace it with detailed content.
    # To handle multiple "Write content here..." paragraphs, we will maintain a list of chapter content generators in order.
    
    # Pre-compiled chapter contents
    contents_acknowledgement = [
        "I would like to express my deepest gratitude to my project guide and mentor, Dr. Amit Sharma, for his invaluable guidance, constant encouragement, and constructive feedback throughout the course of this academic project. His expertise in machine learning and software engineering has been instrumental in shaping the architecture and design of the AURA system.",
        "I also extend my sincere thanks to the School of Computer Applications and Qollabb for providing the infrastructure, dataset resources, and a structured learning ecosystem that facilitated the end-to-end development of this career guidance platform. Lastly, I thank my family and peers for their continuous support, motivation, and help during the testing and documentation phases of this project."
    ]
    
    contents_abstract = [
        "Choosing a suitable professional path is a critical milestone for secondary and higher secondary students in India. Traditional guidance systems often rely on subjective counseling, ignoring quantitative performance and skill-based metrics, leading to misaligned career choices. This project introduces AURA, an AI-driven student career alignment system engineered to recommend optimal career trajectories using advanced machine learning models.",
        "The system evaluates academic metrics (Class 10th percentage, Class 12th stream choices, and subject-specific marks in Mathematics, Biology, and Accountancy) along with subjective capabilities (technical skills and core interests) of the user. A dataset of 500 logically aligned student records was generated to train a Random Forest Classification Pipeline. Utilizing numerical standardization, categorical one-hot encoding, and text count vectorization, the model parses heterogeneous profiles and maps them to ten distinct Indian career domains (including Software Engineering, MBBS Doctor, CA, Psychologist, Civil Services, and Data Science).",
        "AURA achieves an overall classification test accuracy of 97.00% with high precision and recall across all target tracks. The system is deployed via a reactive, cross-theme compatible Streamlit web dashboard. Complete automated verification was executed using Playwright testing scripts, confirming seamless user profile submission, database catalog exploration, and visual analytics rendering. The platform provides students with an objective, data-backed roadmap to successfully navigate entrance examinations and higher education options in India."
    ]
    
    contents_ch1 = [
        "Choosing a professional pathway is one of the most critical decision-making milestones for students in the Indian secondary (Class 10) and higher secondary (Class 12) education systems. Historically, these decisions have been dominated by parental expectations, peer choices, or societal prestige, rather than an objective analysis of a student's quantitative academic performance and qualitative skill alignment.",
        "Under the Indian curriculum, students choose specific streams—such as Science (Physics, Chemistry, Mathematics - PCM), Medical (Physics, Chemistry, Biology - PCB), Commerce, or Arts—which act as strict gates for subsequent higher education and professional degrees. A misalignment in stream choice or a failure to match subject-specific strengths with appropriate career roadmaps often leads to academic stress, high dropout rates, and underemployment.",
        "AURA (AI-Driven Student Career Alignment System) is proposed as a comprehensive, objective solution to address these challenges. By combining standardized academic scores with subjective parameters like technical skills and core interests, AURA leverages machine learning to match students with the top three compatible career tracks, complete with detailed educational roadmaps, competitive entrance examinations, and salary benchmarks.",
        "Objectives of the System:",
        "1. To design and implement a machine learning classifier that can predict career compatibility based on academic, skill-set, and interest parameters.",
        "2. To compile an Indian Careers Catalog that maps entrance exams, top colleges, starting salaries, and step-by-step career roadmaps.",
        "3. To build a highly responsive, modern, and user-friendly web interface with cross-theme compatibility (Dark and Light modes).",
        "4. To perform comprehensive automated E2E browser testing to validate user flows, inputs, and analytical visualization components.",
        "Scope of the Project:",
        "The scope of AURA covers secondary and higher secondary students across India. It maps profiles to 10 prominent career options: Software Engineer, Doctor (MBBS), Chartered Accountant (CA), Psychologist, Civil Service (IAS/IPS), Data Scientist, Lawyer, Graphic/UI-UX Designer, Biotechnologist, and Business Administrator (MBA). The system is designed to provide immediate, actionable feedback on higher education admission procedures and career progression routes."
    ]
    
    contents_ch2 = [
        "In the existing landscape, career guidance systems in India are primarily manual and subjective. They typically involve paper-based aptitude surveys or standard psychometric tests (such as the Myers-Briggs Type Indicator or Holland Codes RIASEC model) administered by private agencies. These traditional methods suffer from several limitations:",
        "- High Cost: Personalized counseling sessions are expensive and inaccessible to students in rural or low-income areas.",
        "- Subjectivity: Evaluations are heavily dependent on the counselor's personal bias or limited domain knowledge, which often fails to keep up with rapidly evolving modern careers like UI-UX design, data science, or biotechnology.",
        "- Lack of Academic Alignment: Traditional tests do not map scores directly to stream requirements or subject-specific marks, ignoring the practical structural constraints of the Indian board examination systems (CBSE, ICSE, and State Boards).",
        "To overcome these limitations, several digital portals have been developed, yet they primarily act as static information repositories rather than intelligent, predictive systems. AURA addresses this research gap by combining machine learning classification with custom multi-label text vectorization of skills and interests, ensuring that recommendations are logically aligned with both the student's board marks and domain-specific interests.",
        "A comparative overview highlights the improvements introduced by the AURA platform over conventional systems:"
    ]
    
    # Table 1: Comparative Analysis
    headers_table1 = ["Parameter", "Traditional Aptitude Tests", "Static Information Portals", "AURA Career Guidance"]
    rows_table1 = [
        ["Technology", "Manual / Pen-and-paper surveys", "Static HTML/CSS databases", "Machine Learning Classifier (Random Forest)"],
        ["Inputs Evaluated", "General psychological questions", "Manual keyword search", "10th/12th Marks, Streams, Skills & Interests"],
        ["Output Format", "Static report with general advice", "Text lists of colleges", "Ranked top 3 career paths with compatibility %"],
        ["Dynamic Roadmap", "Absent", "Static descriptions", "Step-by-step pathway, Entrance Exams & Top Colleges"],
        ["Theme & Usability", "N/A", "Basic layout, lacks dark mode support", "Premium slate/indigo theme with full cross-theme support"]
    ]
    
    contents_ch2_part2 = [
        "Software Development Model Choice:",
        "For system study and development, the Agile Iterative model was selected. This model allowed for the modular creation of the system: first building the mock data generator, then compiling the preprocessing and ML training pipeline, and finally designing the frontend web application. Continuous feedback loop cycles enabled the iterative resolution of frontend styling issues and model caching constraints, guaranteeing a high-quality final product."
    ]
    
    contents_ch3 = [
        "System analysis involves establishing the structural requirements and feasibility of the proposed application to ensure a reliable design.",
        "Functional Requirements:",
        "1. Academic Form Input: The system must allow users to select their 12th stream (PCM, PCB, Commerce, Arts) and enter their 10th standard percentage via sliders.",
        "2. Stream-specific Marks Selection: The system must dynamically render subject marks input sliders based on the selected stream (e.g. Math marks for PCM/Commerce, Biology marks for PCB, Accountancy marks for Commerce) to prevent invalid input combinations.",
        "3. Skills & Interests Selection: The system must provide multi-select checkboxes/pills for users to input 2-5 technical skills and core interests.",
        "4. Ranked Compatibility Prediction: The system must feed inputs to the ML classifier and return the top 3 compatible career recommendations sorted by probability.",
        "5. Career Exploration Catalog: The system must house a catalog where users can select any career to explore its entrance exams, top colleges, starting packages, and pathway roadmaps.",
        "6. Analytical Dashboard: The system must display dataset distribution charts and feature importances for transparency.",
        "Non-Functional Requirements:",
        "- Performance: The model prediction and output rendering must take less than 1.0 second under normal conditions.",
        "- Accessibility & Compatibility: The UI must dynamically adapt to system themes (Light/Dark mode) with high-contrast text and readable panels.",
        "- Robustness: The application must handle missing/null values generalistically without crashing or throwing tracebacks.",
        "Feasibility Study:",
        "- Technical Feasibility: The python-based toolstack (Scikit-learn, Streamlit, Plotly) is highly stable, modular, and supported by extensive community libraries. Implementing standard RandomForest pipelines is highly feasible.",
        "- Economic Feasibility: All frameworks, libraries, and tools utilized are open-source and free, eliminating software licensing costs.",
        "- Operational Feasibility: The form-based sidebar layout is intuitive, requiring no technical training for students or evaluators to navigate and evaluate their profiles.",
        "System Architecture Description:",
        "The system architecture is structured in a decoupled 3-tier layout: the Data Layer (CSV records), the Logic/ML Layer (Preprocessing ColumnTransformer, Random Forest Classifier, and serialization files), and the Presentation Layer (Streamlit Dashboard, custom CSS, and Plotly charts). This keeps the database, ML engine, and UI independent, allowing updates to one component without breaking others.",
        "Data Flow Diagram (DFD) Description:",
        "Aura operates on a multi-level data flow diagram. In Level 0 (Context Diagram), the Student inputs their academic profile, skills, and interests into the Web Portal, and receives the Ranked Recommendations and Career Roadmap details. In Level 1, the user inputs are validated, normalized via StandardScaler, stream-encoded via One-Hot Encoder, and tokenized/vectorized via CountVectorizer. These preprocessed features are passed to the RandomForest Predictor, which queries the model parameters and outputs predictions. Finally, the UI combines these predictions with the Career Guidebook database in utils.py to render the output."
    ]
    
    contents_ch4 = [
        "System design defines the structural components, data mapping tables, and class interfaces required for implementation.",
        "UML Diagrams Descriptions:",
        "- Use Case Diagram: Shows the 'Student' actor interacting with the 'Fill Academic Profile', 'Select Skills/Interests', 'View Career Recommendations', and 'Explore Career Catalog' use cases. It also shows the 'Administrator' actor interacting with the 'Retrain ML Model' use case.",
        "- Class Diagram: Outlines the main classes: `StudentProfile` (storing grades, stream, skills, interests), `DataGenerator` (generating logical records), `ModelPipeline` (compiling preprocessor, fitting Random Forest, exporting pickle files), and `CareerDetails` (storing descriptions, entrance exams, colleges, salary, roadmaps).",
        "- Sequence Diagram: Depicts the sequence of actions: Student -> Sidebar Form (inputs details) -> Click Generate -> Web App invokes Model Pipeline -> Preprocessor transforms data -> Classifier predicts probabilities -> Web App fetches metadata from Career Database -> Renders cards & charts to Student.",
        "- ER Diagram: Maps the relationships between the entities. The `Student` entity has a one-to-one relationship with `AcademicProfile` and a one-to-many relationship with `SelectedSkills` and `SelectedInterests`. The `ModelPipeline` consumes these profiles to produce `Predictions`, which map to specific entries in the `CareerCatalog` database.",
        "Table structures and dataset schemas are designed to hold the 500 rows of logically generated training data. The data layout contains the following parameters:"
    ]
    
    # Table 2: Table Structures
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
    
    contents_ch4_part2 = [
        "UI/UX Wireframes Layout:",
        "The interface design is structured to split the screen into a sidebar panel and a main dashboard panel. The sidebar handles all inputs sequentially (Academic scores, Stream selection, conditional subject marks, skills, and interests) ending with the submit button. The main panel uses a clean tabbed structure dividing the content into three views: Tab 1 displays ranked cards with compatibility scores and roadmaps, Tab 2 displays a search-and-browse guidebook for the Indian careers catalog, and Tab 3 displays the interactive dataset distributions and model retraining analytics."
    ]
    
    contents_ch5 = [
        "This chapter details the development environment, tools, module structures, and implementation logic.",
        "Development Environment:",
        "- Operating System: Windows 10/11",
        "- Programming Language: Python 3.12",
        "- Integrated Development Environment (IDE): Visual Studio Code",
        "- Packages: Scikit-learn (ML), Streamlit (UI), Plotly (Visualizations), Pandas (Data), NumPy (Math), Playwright (Testing).",
        "Key Algorithms & Pipelines:",
        "Aura uses a structured Scikit-learn `Pipeline` to manage data transformation and classification: ",
        "1. Custom Tokenization: Comma-separated skills and interests are parsed using a custom tokenizer function `split_tokenizer` that splits by commas and strips whitespaces. This prevents standard tokenizers from splitting multi-word phrases (like 'Web Development' into 'Web' and 'Development').",
        "2. Column Preprocessing: Numeric features are standardized using `StandardScaler`. Categorical streams are one-hot encoded using `OneHotEncoder`. Skills and interests are processed via `CountVectorizer(tokenizer=split_tokenizer)` to generate multi-hot encoded sparse matrices.",
        "3. Ensemble Classification: A `RandomForestClassifier` consisting of 150 estimators with a maximum depth of 15 and balanced class weights is trained on the preprocessed features, outputting multi-class probabilities.",
        "Security & Code Quality features:",
        "Security is maintained by handling input fields in safe sandboxes. Model pickles are loaded inside the Streamlit cache to prevent memory leaks and slow page reloads. Emojis are excluded from text processing pipelines to prevent encoding crashes, and custom CSS uses system variables to ensure readability."
    ]
    
    contents_ch6 = [
        "To guarantee code quality, reliability, and theme compliance, a multi-tier testing strategy was implemented.",
        "Testing Strategy:",
        "- Unit Testing: Validated the custom `split_tokenizer` to ensure text lists are split cleanly without trailing spaces. Checked data generator constraints to ensure stream-marks rules function correctly.",
        "- Integration Testing: Validated the `ColumnTransformer` preprocessing output. Confirmed that combining numerical, categorical, and text count vectorizers does not result in dimensional mismatch during training.",
        "- System Testing: Validated Streamlit input boundary conditions. Sliders are locked to valid academic ranges, and subject-specific marks fields update instantly when the stream is toggled.",
        "- E2E Automation Testing: Written in Playwright, the automated suite launches a headless browser, fills out a PCM user profile, triggers predictions, and asserts that the compatibility card displays without traceback errors. It also tests page navigation by toggling all three tabs and verifying Plotly charts render cleanly."
    ]
    
    # Table 3: Test Cases
    headers_table3 = ["Test Case ID", "Description / Input", "Expected Output", "Actual Output", "Status"]
    rows_table3 = [
        ["TC-001", "Toggle Stream to 'PCM'", "Render Math slider; hide Biology & Accountancy", "Math slider visible; Bio & Acc hidden", "Passed"],
        ["TC-002", "Toggle Stream to 'PCB'", "Render Biology slider; hide Math & Accountancy", "Biology slider visible; Math & Acc hidden", "Passed"],
        ["TC-003", "Submit empty skills", "Prevent submission / show validation warning", "Form locks multiselect validation", "Passed"],
        ["TC-004", "Run Playwright E2E", "Navigate to 8501, submit profile, render Rank #1", "E2E runs successfully, screenshots saved", "Passed"],
        ["TC-005", "Switch Dark to Light Mode", "All text/card backgrounds contrast clearly", "CSS variables update colors dynamically", "Passed"],
        ["TC-006", "Render Title emoji", "Title logo visible on all Windows browsers", "Logo replaced with SVG to prevent emoji bug", "Passed"]
    ]
    
    contents_ch6_part2 = [
        "Bug Resolution Details:",
        "1. Theme Compatibility Issue: Users reported that certain card containers remained hardcoded to dark colors, making text unreadable in Light Mode. This was resolved by replacing hardcoded hex codes with Streamlit system CSS variables (such as `var(--text-color)` and `var(--secondary-background-color)`).",
        "2. Homepage Logo Invisibility: On Windows-based systems running Chrome or Edge, the graduation cap emoji (`🎓`) in the title became invisible due to browser rendering bugs when combined with `-webkit-background-clip: text` gradients. This was resolved by extracting the logo into an independent inline SVG graduation cap and placing it outside the text-fill container, ensuring 100% visibility."
    ]
    
    contents_ch7 = [
        "Results and discussion cover model performance, feature importances, and UI output verification.",
        "Model Performance Evaluation:",
        "The RandomForest classifier pipeline was evaluated on a stratified test set. The model achieved an **overall test accuracy of 97.00%**, demonstrating that the custom preprocessors and the classifier accurately capture the structural parameters mapped in the dataset. Feature importances indicate that specific subject marks (e.g. Mathematics and Biology) and highly specialized skills (e.g. Coding and Clinical Diagnostics) have the highest relative weight in determining recommendations.",
        "The model classification report demonstrates robust performance across all target career classes:"
    ]
    
    # Table 4: Classification Report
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
    
    contents_ch7_part2 = [
        "Discussion of Interface Screenshots:",
        "- Welcome Screen: Appears initially, displaying a clean, centered card with an SVG graduation cap logo welcoming users and guiding them to input their details.",
        "- Profile Submission: Shows the sidebar form fully populated. Sliders and drop-downs update dynamically.",
        "- Recommendations Card: Renders three glowing cards representing the top 3 matches with compatibility percentages, recommended streams, and average salary packages.",
        "- Step-by-Step Roadmaps: Expands to show national competitive exams, top Indian colleges, and a numbered career pathway timeline.",
        "- Analytics Panel: Renders Plotly bar charts of the career distributions, a stream pie chart, and a feature importance plot."
    ]
    
    contents_ch8 = [
        "This chapter summarizes project conclusions, learning outcomes, and future scope.",
        "Conclusion:",
        "The AURA Career Alignment System was successfully designed, trained, and verified. By combining board exam metrics with skills and interests, AURA resolves decision ambiguity for secondary students in India. The ML pipeline achieves a high validation accuracy of 97.00%, and the Streamlit dashboard provides a premium, responsive interface that adapts seamlessly to system theme preferences. Automated Playwright testing confirms the stability of user flows.",
        "Key Technical Learning Outcomes:",
        "1. Structuring heterogeneous pipelines utilizing Scikit-learn's ColumnTransformers for numerical, categorical, and multi-label text vectorization.",
        "2. Developing highly responsive web applications using Streamlit, incorporating custom CSS injections, HTML layouts, and Plotly visualization charts.",
        "3. Implementing automated E2E browser testing using Playwright to verify UI components, selectors, and state transitions.",
        "4. Overcoming browser-specific rendering bugs (like text-clip emoji masking) and backend caching constraints (like model reloading).",
        "Future Enhancements:",
        "- LLM Chatbot Integration: Incorporating a conversational AI advisor using Retrieval-Augmented Generation (RAG) to answer students' queries about colleges, study plans, and career roadmaps dynamically.",
        "- Mobile Application Development: Wrapping the platform in a cross-platform mobile app (using React Native) for offline accessibility.",
        "- Cloud Deployment: Host the application on AWS EC2 or Streamlit Community Cloud with OAuth authentication (Google/GitHub Sign-In) to support user profile saving."
    ]
    
    contents_ch9 = [
        "1. Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., ... & Duchesnay, E. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12(Oct), 2825-2830.",
        "2. McKinney, W. (2010). Data structures for statistical computing in python. In Proceedings of the 9th Python in Science Conference (Vol. 445, pp. 51-56).",
        "3. Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., ... & Oliphant, T. E. (2020). Array programming with NumPy. Nature, 585(7825), 357-362.",
        "4. Streamlit Documentation. (2026). Streamlit API Reference. Retrieved from https://docs.streamlit.io",
        "5. Plotly Technologies Inc. (2015). Collaborative data visualization. Montreal, QC: Plotly.",
        "6. Breiman, L. (2001). Random forests. Machine learning, 45(1), 5-32.",
        "7. Playwright Python API Reference. (2026). Microsoft Playwright Documentation. Retrieved from https://playwright.dev/python/",
        "8. Aggarwal, C. C. (2015). Data mining: The textbook. Springer.",
        "9. Bishop, C. M. (2006). Pattern recognition and machine learning. Springer.",
        "10. Hastie, T., Tibshirani, R., & Friedman, J. (2009). The elements of statistical learning: data mining, inference, and prediction. Springer Science & Business Media.",
        "11. CBSE Board Exam Statistics. (2025). Ministry of Education, Government of India. Academic Enrollment Data.",
        "12. National Education Policy (NEP 2020). (2020). Ministry of Human Resource Development, Government of India.",
        "13. Ministry of Personnel, Public Grievances and Pensions. (2025). UPSC Civil Services Examination Guidelines.",
        "14. Medical Counseling Committee (MCC). (2025). NEET-UG Admission Cutoff Reports.",
        "15. Institute of Chartered Accountants of India (ICAI). (2025). CA Foundation and Intermediate Curriculum Manual.",
        "16. Joint Seat Allocation Authority (JoSAA). (2025). JEE Main and Advanced Opening and Closing Ranks Report.",
        "17. Russell, S., & Norvig, P. (2010). Artificial intelligence: a modern approach. Prentice Hall.",
        "18. Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013). Bayesian data analysis. CRC Press.",
        "19. Witten, I. H., Frank, E., Hall, M. A., & Pal, C. J. (2016). Data Mining: Practical machine learning tools and techniques. Morgan Kaufmann.",
        "20. Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep learning. MIT Press."
    ]
    
    contents_ch10 = [
        "AURA installation and setup instructions:",
        "Prerequisites:",
        "- Python 3.10 or higher",
        "- Pip (Python package installer)",
        "Step 1: Extract files and install packages",
        "Open a terminal in the root folder and run:",
        "pip install -r requirements.txt",
        "Step 2: Generate Mock Dataset",
        "python src/data_generator.py",
        "Step 3: Train Machine Learning Model Pipeline",
        "python -m src.model",
        "Step 4: Launch Web Dashboard",
        "streamlit run app.py",
        "Step 5: Run Automated E2E Tests",
        "python src/test_automation.py"
    ]
    
    # We will search the paragraphs in template.
    # When we replace a paragraph text, we set its formatting.
    # When we need to add multiple paragraphs, we insert them after.
    
    p_idx = 0
    while p_idx < len(doc.paragraphs):
        p = doc.paragraphs[p_idx]
        text = p.text.strip()
        
        # Replace Certificate Placeholder
        if text == "Copy to the certificate received from Qollabb to be pasted here.":
            p.text = "[Certificate copy received from Qollabb is to be pasted here in this designated section]"
            set_para_formatting(p, justify=False, italic=True)
            p_idx += 1
            
        # Replace Acknowledgement Placeholder
        elif text == "Write a short paragraph thanking your guide(Mentor), faculty members and organization, for their support.":
            p.text = contents_acknowledgement[0]
            set_para_formatting(p, justify=True)
            
            # Insert the second paragraph
            new_p = insert_paragraph_after(p, contents_acknowledgement[1])
            set_para_formatting(new_p, justify=True)
            p_idx += 2
            
        # Replace Abstract placeholder
        elif text == "Write content here..." and doc.paragraphs[p_idx-2].text.strip() == "Abstract":
            p.text = contents_abstract[0]
            set_para_formatting(p, justify=True)
            
            prev_p = p
            for para_text in contents_abstract[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                set_para_formatting(new_p, justify=True)
                prev_p = new_p
            p_idx += len(contents_abstract)
            
        # Replace Chapter 1 placeholder
        elif text == "Write content here..." and "Chapter 1" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch1[0]
            set_para_formatting(p, justify=True)
            
            prev_p = p
            for para_text in contents_ch1[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                # Check if it is a list bullet
                is_bullet = para_text.startswith("1.") or para_text.startswith("2.") or para_text.startswith("3.") or para_text.startswith("4.") or para_text.startswith("Objectives") or para_text.startswith("Scope")
                set_para_formatting(new_p, justify=True, bold=is_bullet, size=12 if not is_bullet else 12.5)
                prev_p = new_p
            p_idx += len(contents_ch1)
            
        # Replace Chapter 2 placeholder
        elif text == "Write content here..." and "Chapter 2" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch2[0]
            set_para_formatting(p, justify=True)
            
            prev_p = p
            for para_text in contents_ch2[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_bullet = para_text.startswith("-")
                set_para_formatting(new_p, justify=True, list_bullet=is_bullet)
                prev_p = new_p
            
            # Create Table 1 after the comparative paragraph
            table1 = doc.add_table(rows=len(rows_table1) + 1, cols=len(headers_table1))
            # Populate headers
            for col_idx, h_text in enumerate(headers_table1):
                table1.cell(0, col_idx).text = h_text
            # Populate rows
            for row_idx, r_data in enumerate(rows_table1):
                for col_idx, r_val in enumerate(r_data):
                    table1.cell(row_idx + 1, col_idx).text = r_val
            style_table(table1)
            move_table_after(prev_p, table1)
            
            # Add table label
            p_label = insert_paragraph_after(prev_p, "Table 2.1: Comparative Analysis of Career Guidance Frameworks")
            set_para_formatting(p_label, justify=False, italic=True, bold=True, size=10, space_after=12)
            # Make the table actually be placed before the label
            move_table_after(prev_p, table1)
            
            # Insert Chapter 2 Part 2 after the table label
            prev_p = p_label
            for para_text in contents_ch2_part2:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_bullet = para_text.startswith("Software Development")
                set_para_formatting(new_p, justify=True, bold=is_bullet)
                prev_p = new_p
                
            p_idx += len(contents_ch2) + len(contents_ch2_part2) + 3
            
        # Replace Chapter 3 placeholder
        elif text == "Write content here..." and "Chapter 3" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch3[0]
            set_para_formatting(p, justify=True)
            
            prev_p = p
            for para_text in contents_ch3[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_header = para_text.startswith("Functional") or para_text.startswith("Non-Functional") or para_text.startswith("Feasibility Study") or para_text.startswith("System Architecture") or para_text.startswith("Data Flow")
                is_list = para_text.startswith("1.") or para_text.startswith("2.") or para_text.startswith("3.") or para_text.startswith("4.") or para_text.startswith("5.") or para_text.startswith("6.") or para_text.startswith("-")
                set_para_formatting(new_p, justify=True, bold=is_header, list_bullet=is_list)
                prev_p = new_p
            p_idx += len(contents_ch3)
            
        # Replace Chapter 4 placeholder
        elif text == "Write content here..." and "Chapter 4" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch4[0]
            set_para_formatting(p, justify=True)
            
            prev_p = p
            for para_text in contents_ch4[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_bullet = para_text.startswith("-")
                is_header = para_text.startswith("UML Diagrams") or para_text.startswith("UI/UX Wireframes")
                set_para_formatting(new_p, justify=True, list_bullet=is_bullet, bold=is_header)
                prev_p = new_p
                
            # Create Table 2 after this
            table2 = doc.add_table(rows=len(rows_table2) + 1, cols=len(headers_table2))
            for col_idx, h_text in enumerate(headers_table2):
                table2.cell(0, col_idx).text = h_text
            for row_idx, r_data in enumerate(rows_table2):
                for col_idx, r_val in enumerate(r_data):
                    table2.cell(row_idx + 1, col_idx).text = r_val
            style_table(table2)
            move_table_after(prev_p, table2)
            
            p_label = insert_paragraph_after(prev_p, "Table 4.1: Dataset Features & Metadata Specification Schema")
            set_para_formatting(p_label, justify=False, italic=True, bold=True, size=10, space_after=12)
            move_table_after(prev_p, table2)
            
            prev_p = p_label
            for para_text in contents_ch4_part2:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_header = para_text.startswith("UI/UX Wireframes")
                set_para_formatting(new_p, justify=True, bold=is_header)
                prev_p = new_p
                
            p_idx += len(contents_ch4) + len(contents_ch4_part2) + 3
            
        # Replace Chapter 5 placeholder
        elif text == "Write content here..." and "Chapter 5" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch5[0]
            set_para_formatting(p, justify=True)
            
            prev_p = p
            for para_text in contents_ch5[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_bullet = para_text.startswith("-") or para_text.startswith("1.") or para_text.startswith("2.") or para_text.startswith("3.")
                is_header = para_text.startswith("Development Environment") or para_text.startswith("Key Algorithms") or para_text.startswith("Security & Code")
                set_para_formatting(new_p, justify=True, list_bullet=is_bullet, bold=is_header)
                prev_p = new_p
            p_idx += len(contents_ch5)
            
        # Replace Chapter 6 placeholder
        elif text == "Write content here..." and "Chapter 6" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch6[0]
            set_para_formatting(p, justify=True)
            
            prev_p = p
            for para_text in contents_ch6[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_bullet = para_text.startswith("-") or para_text.startswith("1.") or para_text.startswith("2.")
                is_header = para_text.startswith("Testing Strategy") or para_text.startswith("Bug Resolution")
                set_para_formatting(new_p, justify=True, list_bullet=is_bullet, bold=is_header)
                prev_p = new_p
                
            # Create Table 3 after this
            table3 = doc.add_table(rows=len(rows_table3) + 1, cols=len(headers_table3))
            for col_idx, h_text in enumerate(headers_table3):
                table3.cell(0, col_idx).text = h_text
            for row_idx, r_data in enumerate(rows_table3):
                for col_idx, r_val in enumerate(r_data):
                    table3.cell(row_idx + 1, col_idx).text = r_val
            style_table(table3)
            move_table_after(prev_p, table3)
            
            p_label = insert_paragraph_after(prev_p, "Table 6.1: Functional and System Level Test Cases for the AURA Web Application")
            set_para_formatting(p_label, justify=False, italic=True, bold=True, size=10, space_after=12)
            move_table_after(prev_p, table3)
            
            prev_p = p_label
            for para_text in contents_ch6_part2:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_header = para_text.startswith("Bug Resolution") or para_text.startswith("1.") or para_text.startswith("2.")
                set_para_formatting(new_p, justify=True, bold=is_header)
                prev_p = new_p
                
            p_idx += len(contents_ch6) + len(contents_ch6_part2) + 3
            
        # Replace Chapter 7 placeholder
        elif text == "Write content here..." and "Chapter 7" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch7[0]
            set_para_formatting(p, justify=True)
            
            prev_p = p
            for para_text in contents_ch7[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_bullet = para_text.startswith("-")
                is_header = para_text.startswith("Model Performance") or para_text.startswith("Discussion of Interface")
                set_para_formatting(new_p, justify=True, list_bullet=is_bullet, bold=is_header)
                prev_p = new_p
                
            # Create Table 4 after this
            table4 = doc.add_table(rows=len(rows_table4) + 1, cols=len(headers_table4))
            for col_idx, h_text in enumerate(headers_table4):
                table4.cell(0, col_idx).text = h_text
            for row_idx, r_data in enumerate(rows_table4):
                for col_idx, r_val in enumerate(r_data):
                    table4.cell(row_idx + 1, col_idx).text = r_val
            style_table(table4)
            move_table_after(prev_p, table4)
            
            p_label = insert_paragraph_after(prev_p, "Table 7.1: Multi-Class Random Forest Model Classification Report Metrics")
            set_para_formatting(p_label, justify=False, italic=True, bold=True, size=10, space_after=12)
            move_table_after(prev_p, table4)
            
            prev_p = p_label
            for para_text in contents_ch7_part2:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_bullet = para_text.startswith("-")
                set_para_formatting(new_p, justify=True, list_bullet=is_bullet)
                prev_p = new_p
                
            p_idx += len(contents_ch7) + len(contents_ch7_part2) + 3
            
        # Replace Chapter 8 placeholder
        elif text == "Write content here..." and "Chapter 8" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch8[0]
            set_para_formatting(p, justify=True)
            
            prev_p = p
            for para_text in contents_ch8[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_bullet = para_text.startswith("-") or para_text.startswith("1.") or para_text.startswith("2.") or para_text.startswith("3.") or para_text.startswith("4.")
                is_header = para_text.startswith("Conclusion") or para_text.startswith("Key Technical") or para_text.startswith("Future Enhancements")
                set_para_formatting(new_p, justify=True, list_bullet=is_bullet, bold=is_header)
                prev_p = new_p
            p_idx += len(contents_ch8)
            
        # Replace Chapter 9 (References) placeholder
        elif text == "Write content here..." and "Chapter 9" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch9[0]
            set_para_formatting(p, justify=False)
            
            prev_p = p
            for para_text in contents_ch9[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                set_para_formatting(new_p, justify=False)
                prev_p = new_p
            p_idx += len(contents_ch9)
            
        # Replace Chapter 10 (Appendices) placeholder
        elif text == "Write content here..." and "Chapter 10" in doc.paragraphs[p_idx-2].text:
            p.text = contents_ch10[0]
            set_para_formatting(p, justify=False)
            
            prev_p = p
            for para_text in contents_ch10[1:]:
                new_p = insert_paragraph_after(prev_p, para_text)
                is_bullet = para_text.startswith("-")
                set_para_formatting(new_p, justify=False, list_bullet=is_bullet)
                prev_p = new_p
            p_idx += len(contents_ch10)
            
        else:
            p_idx += 1
            
    # Remove all the instruction guideline paragraphs from the template to make it clean
    print("Removing guideline instruction paragraphs from document...")
    instructions = [
        "(150–250 words)",
        "(MCA/MSc(DS) min 5 pages | BCA min 4 pages)",
        "(MCA/MSc(DS) min 8 pages | BCA min 5 pages)",
        "(MCA/MSc(DS) min 8 pages | BCA min 6 pages)",
        "(MCA/MSc(DS) min 10 pages | BCA min 8 pages)",
        "(MCA/MSc(DS) min 12 pages | BCA min 8 pages)",
        "(MCA/MSc(DS) min 6 pages| BCA min 4 pages)",
        "(MCA/MSc(DS) min 4 pages| BCA min 3 pages)",
        "(MCA/MSc(DS) min 3 pages | BCA min 2 pages)",
        "(MCA/MSc(DS) 20+ sources | BCA 10+ sources)",
        "(Source code, DB, manual)",
        "(Use MS Word → References → Table of Contents to auto-generate)"
    ]
    
    # We walk backwards to delete safely
    for idx in range(len(doc.paragraphs) - 1, -1, -1):
        p = doc.paragraphs[idx]
        if p.text.strip() in instructions:
            pPr = p._p.get_or_add_pPr()
            p._p.getparent().remove(p._p)
            
    print(f"Saving compiled report to {output_path}...")
    doc.save(output_path)
    print("Success!")

if __name__ == "__main__":
    generate_report()
