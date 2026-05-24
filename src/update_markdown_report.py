import os
import sys

def update_markdown():
    output_path = "DOCUMENTATION.md"
    
    contents = """# AURA: AI-Driven Student Career Recommendation System
### Academic Project & Technical Report (Indian Education System)

---

## Certificate
*[Certificate copy received from Qollabb is to be pasted here in this designated section]*

---

## Declaration
I, **Bhavesh Katyal**, hereby solemnly declare that the project report titled **"AURA: AI-Driven Student Career Recommendation System"** submitted in partial fulfillment of the requirements for the award of the degree of Master of Science (Data Science) MSc (DS) / Master of Computer Applications (MCA) is my original work.

I further declare that:
- This project has been carried out by me during the academic year **2025-2026** under the supervision of **Dr. Amit Sharma (Project Guide)**.
- The work has not been submitted previously to any other university, institution, or examination body for the award of any degree, diploma, or certification.
- All sources of information used in this report have been duly acknowledged and referenced in accordance with academic ethics and plagiarism norms.
- The data presented in this report is authentic to the best of my knowledge and has not been fabricated or manipulated.
- I understand that if any part of this declaration is found to be false, my project may be rejected and disciplinary action may be taken as per institutional rules.

Place: New Delhi  
Date: 23rd May 2026  
Student Signature: ____________________  
Student Name: **Bhavesh Katyal**  
Enrollment No: **A1024567201**

---

## Acknowledgement
I would like to express my deepest gratitude to my project guide and mentor, Dr. Amit Sharma, for his invaluable guidance, constant encouragement, and constructive feedback throughout the course of this academic project. His expertise in machine learning and software engineering has been instrumental in shaping the architecture and design of the AURA system.

I also extend my sincere thanks to the School of Computer Applications and Qollabb for providing the infrastructure, dataset resources, and a structured learning ecosystem that facilitated the end-to-end development of this career guidance platform. Lastly, I thank my family and peers for their continuous support, motivation, and help during the testing and documentation phases of this project.

---

## Abstract
Choosing a suitable professional path is a critical milestone for secondary and higher secondary students in India. Traditional guidance systems often rely on subjective counseling, ignoring quantitative performance and skill-based metrics, leading to misaligned career choices. This project introduces AURA, an AI-driven student career alignment system engineered to recommend optimal career trajectories using advanced machine learning models.

The system evaluates academic metrics (Class 10th percentage, Class 12th stream choices, and subject-specific marks in Mathematics, Biology, and Accountancy) along with subjective capabilities (technical skills and core interests) of the user. A dataset of 500 logically aligned student records was generated to train a Random Forest Classification Pipeline. Utilizing numerical standardization, categorical one-hot encoding, and text count vectorization, the model parses heterogeneous profiles and maps them to ten distinct Indian career domains (including Software Engineering, MBBS Doctor, CA, Psychologist, Civil Services, and Data Science).

AURA achieves an overall classification test accuracy of 97.00% with high precision and recall across all target tracks. The system is deployed via a reactive, cross-theme compatible Streamlit web dashboard. Complete automated verification was executed using Playwright testing scripts, confirming seamless user profile submission, database catalog exploration, and visual analytics rendering. The platform provides students with an objective, data-backed roadmap to successfully navigate entrance examinations and higher education options in India.

---

## Chapter 1: Introduction
Choosing a professional pathway is one of the most critical decision-making milestones for students in the Indian secondary (Class 10) and higher secondary (Class 12) education systems. Historically, these decisions have been dominated by parental expectations, peer choices, or societal prestige, rather than an objective analysis of a student's quantitative academic performance and qualitative skill alignment.

Under the Indian curriculum, students choose specific streams—such as Science (Physics, Chemistry, Mathematics - PCM), Medical (Physics, Chemistry, Biology - PCB), Commerce, or Arts—which act as strict gates for subsequent higher education and professional degrees. A misalignment in stream choice or a failure to match subject-specific strengths with appropriate career roadmaps often leads to academic stress, high dropout rates, and underemployment.

AURA (AI-Driven Student Career Alignment System) is proposed as a comprehensive, objective solution to address these challenges. By combining standardized academic scores with subjective parameters like technical skills and core interests, AURA leverages machine learning to match students with the top three compatible career tracks, complete with detailed educational roadmaps, competitive entrance examinations, and salary benchmarks.

### Objectives of the System:
- To design and implement a machine learning classifier that can predict career compatibility based on academic, skill-set, and interest parameters.
- To compile an Indian Careers Catalog that maps entrance exams, top colleges, starting salaries, and step-by-step career roadmaps.
- To build a highly responsive, modern, and user-friendly web interface with cross-theme compatibility (Dark and Light modes).
- To perform comprehensive automated E2E browser testing to validate user flows, inputs, and analytical visualization components.

### Scope of the Project:
The scope of AURA covers secondary and higher secondary students across India. It maps profiles to 10 prominent career options: Software Engineer, Doctor (MBBS), Chartered Accountant (CA), Psychologist, Civil Service (IAS/IPS), Data Scientist, Lawyer, Graphic/UI-UX Designer, Biotechnologist, and Business Administrator (MBA). The system is designed to provide immediate, actionable feedback on higher education admission procedures and career progression routes.

---

## Chapter 2: Literature Review / System Study
In the existing landscape, career guidance systems in India are primarily manual and subjective. They typically involve paper-based aptitude surveys or standard psychometric tests (such as the Myers-Briggs Type Indicator or Holland Codes RIASEC model) administered by private agencies. These traditional methods suffer from several limitations:
- **High Cost**: Personalized counseling sessions are expensive and inaccessible to students in rural or low-income areas.
- **Subjectivity**: Evaluations are heavily dependent on the counselor's personal bias or limited domain knowledge, which often fails to keep up with rapidly evolving modern careers like UI-UX design, data science, or biotechnology.
- **Lack of Academic Alignment**: Traditional tests do not map scores directly to stream requirements or subject-specific marks, ignoring the practical structural constraints of the Indian board examination systems (CBSE, ICSE, and State Boards).

To overcome these limitations, several digital portals have been developed, yet they primarily act as static information repositories rather than intelligent, predictive systems. AURA addresses this research gap by combining machine learning classification with custom multi-label text vectorization of skills and interests, ensuring that recommendations are logically aligned with both the student's board marks and domain-specific interests.

A comparative overview highlights the improvements introduced by the AURA platform over conventional systems:

| Parameter | Traditional Aptitude Tests | Static Information Portals | AURA Career Guidance |
| :--- | :--- | :--- | :--- |
| **Technology** | Manual / Pen-and-paper surveys | Static HTML/CSS databases | Machine Learning Classifier (Random Forest) |
| **Inputs Evaluated** | General psychological questions | Manual keyword search | 10th/12th Marks, Streams, Skills & Interests |
| **Output Format** | Static report with general advice | Text lists of colleges | Ranked top 3 career paths with compatibility % |
| **Dynamic Roadmap** | Absent | Static descriptions | Step-by-step pathway, Entrance Exams & Top Colleges |
| **Theme & Usability** | N/A | Basic layout, lacks dark mode support | Premium slate/indigo theme with full cross-theme support |

### Software Development Model Choice:
For system study and development, the Agile Iterative model was selected. This model allowed for the modular creation of the system: first building the mock data generator, then compiling the preprocessing and ML training pipeline, and finally designing the frontend web application. Continuous feedback loop cycles enabled the iterative resolution of frontend styling issues and model caching constraints, guaranteeing a high-quality final product.

---

## Chapter 3: System Analysis
System analysis involves establishing the structural requirements and feasibility of the proposed application to ensure a reliable design.

### Functional Requirements:
- **Academic Form Input**: The system must allow users to select their 12th stream (PCM, PCB, Commerce, Arts) and enter their 10th standard percentage via sliders.
- **Stream-specific Marks Selection**: The system must dynamically render subject marks input sliders based on the selected stream (e.g. Math marks for PCM/Commerce, Biology marks for PCB, Accountancy marks for Commerce) to prevent invalid input combinations.
- **Skills & Interests Selection**: The system must provide multi-select checkboxes/pills for users to input 2-5 technical skills and core interests.
- **Ranked Compatibility Prediction**: The system must feed inputs to the ML classifier and return the top 3 compatible career recommendations sorted by probability.
- **Career Exploration Catalog**: The system must house a catalog where users can select any career to explore its entrance exams, top colleges, starting packages, and pathway roadmaps.
- **Analytical Dashboard**: The system must display dataset distribution charts and feature importances for transparency.

### Non-Functional Requirements:
- **Performance**: The model prediction and output rendering must take less than 1.0 second under normal conditions.
- **Accessibility & Compatibility**: The UI must dynamically adapt to system themes (Light/Dark mode) with high-contrast text and readable panels.
- **Robustness**: The application must handle missing/null values generalistically without crashing or throwing tracebacks.

### Feasibility Study:
- **Technical Feasibility**: The python-based toolstack (Scikit-learn, Streamlit, Plotly) is highly stable, modular, and supported by extensive community libraries. Implementing standard RandomForest pipelines is highly feasible.
- **Economic Feasibility**: All frameworks, libraries, and tools utilized are open-source and free, eliminating software licensing costs.
- **Operational Feasibility**: The form-based sidebar layout is intuitive, requiring no technical training for students or evaluators to navigate and evaluate their profiles.

### System Architecture Description:
The system architecture is structured in a decoupled 3-tier layout: the Data Layer (CSV records), the Logic/ML Layer (Preprocessing ColumnTransformer, Random Forest Classifier, and serialization files), and the Presentation Layer (Streamlit Dashboard, custom CSS, and Plotly charts). This keeps the database, ML engine, and UI independent, allowing updates to one component without breaking others.

### Data Flow Diagram (DFD) Description:
Aura operates on a multi-level data flow diagram. In Level 0 (Context Diagram), the Student inputs their academic profile, skills, and interests into the Web Portal, and receives the Ranked Recommendations and Career Roadmap details. In Level 1, the user inputs are validated, normalized via StandardScaler, stream-encoded via One-Hot Encoder, and tokenized/vectorized via CountVectorizer. These preprocessed features are passed to the RandomForest Predictor, which queries the model parameters and outputs predictions. Finally, the UI combines these predictions with the Career Guidebook database in utils.py to render the output.

---

## Chapter 4: System Design
System design defines the structural components, data mapping tables, and class interfaces required for implementation.

### UML Diagrams Descriptions:
- **Use Case Diagram**: Shows the 'Student' actor interacting with the 'Fill Academic Profile', 'Select Skills/Interests', 'View Career Recommendations', and 'Explore Career Catalog' use cases. It also shows the 'Administrator' actor interacting with the 'Retrain ML Model' use case.
- **Class Diagram**: Outlines the main classes: `StudentProfile` (storing grades, stream, skills, interests), `DataGenerator` (generating logical records), `ModelPipeline` (compiling preprocessor, fitting Random Forest, exporting pickle files), and `CareerDetails` (storing descriptions, entrance exams, colleges, salary, roadmaps).
- **Sequence Diagram**: Depicts the sequence of actions: Student -> Sidebar Form (inputs details) -> Click Generate -> Web App invokes Model Pipeline -> Preprocessor transforms data -> Classifier predicts probabilities -> Web App fetches metadata from Career Database -> Renders cards & charts to Student.
- **ER Diagram**: Maps the relationships between the entities. The `Student` entity has a one-to-one relationship with `AcademicProfile` and a one-to-many relationship with `SelectedSkills` and `SelectedInterests`. The `ModelPipeline` consumes these profiles to produce `Predictions`, which map to specific entries in the `CareerCatalog` database.

Table structures and dataset schemas are designed to hold the 500 rows of logically generated training data. The data layout contains the following parameters:

| Field Name | Data Type | Range / Allowed Values | Description |
| :--- | :--- | :--- | :--- |
| **10th_Percentage** | Float | 35.0 - 98.8 | Overall secondary school score (baseline academic indicator) |
| **12th_Stream** | String | PCM, PCB, Commerce, Arts | Higher secondary stream specialization constraint |
| **12th_Math_Marks** | Integer | 0 - 100 | Mathematics score (0 if not taken in stream) |
| **12th_Biology_Marks** | Integer | 0 - 100 | Biology score (0 if not taken in stream) |
| **12th_Accountancy_Marks** | Integer | 0 - 100 | Accountancy score (0 if not taken in stream) |
| **Technical_Skills** | String | Python, SQL, Auditing, etc. | List of selected professional capabilities |
| **Core_Interests** | String | Coding, Healthcare, Finance, etc. | List of personal career-aligned interests |
| **Recommended_Career** | String | Data Scientist, CA, Lawyer, etc. | Optimal matching career path class |

### UI/UX Wireframes Layout:
The interface design is structured to split the screen into a sidebar panel and a main dashboard panel. The sidebar handles all inputs sequentially (Academic scores, Stream selection, conditional subject marks, skills, and interests) ending with the submit button. The main panel uses a clean tabbed structure dividing the content into three views: Tab 1 displays ranked cards with compatibility scores and roadmaps, Tab 2 displays a search-and-browse guidebook for the Indian careers catalog, and Tab 3 displays the interactive dataset distributions and model retraining analytics.

---

## Chapter 5: System Implementation
This chapter details the development environment, tools, module structures, and implementation logic.

### Development Environment:
- **Operating System**: Windows 10/11
- **Programming Language**: Python 3.12
- **Integrated Development Environment (IDE)**: Visual Studio Code
- **Packages**: Scikit-learn (ML), Streamlit (UI), Plotly (Visualizations), Pandas (Data), NumPy (Math), Playwright (Testing).

### Key Algorithms & Pipelines:
Aura uses a structured Scikit-learn `Pipeline` to manage data transformation and classification:
1. **Custom Tokenization**: Comma-separated skills and interests are parsed using a custom tokenizer function `split_tokenizer` that splits by commas and strips whitespaces. This prevents standard tokenizers from splitting multi-word phrases (like 'Web Development' into 'Web' and 'Development').
2. **Column Preprocessing**: Numeric features are standardized using `StandardScaler`. Categorical streams are one-hot encoded using `OneHotEncoder`. Skills and interests are processed via `CountVectorizer(tokenizer=split_tokenizer)` to generate multi-hot encoded sparse matrices.
3. **Ensemble Classification**: A `RandomForestClassifier` consisting of 150 estimators with a maximum depth of 15 and balanced class weights is trained on the preprocessed features, outputting multi-class probabilities.

### Security & Code Quality features:
Security is maintained by handling input fields in safe sandboxes. Model pickles are loaded inside the Streamlit cache to prevent memory leaks and slow page reloads. Emojis are excluded from text processing pipelines to prevent encoding crashes, and custom CSS uses system variables to ensure readability.

---

## Chapter 6: Testing
To guarantee code quality, reliability, and theme compliance, a multi-tier testing strategy was implemented.

### Testing Strategy:
- **Unit Testing**: Validated the custom `split_tokenizer` to ensure text lists are split cleanly without trailing spaces. Checked data generator constraints to ensure stream-marks rules function correctly.
- **Integration Testing**: Validated the `ColumnTransformer` preprocessing output. Confirmed that combining numerical, categorical, and text count vectorizers does not result in dimensional mismatch during training.
- **System Testing**: Validated Streamlit input boundary conditions. Sliders are locked to valid academic ranges, and subject-specific marks fields update instantly when the stream is toggled.
- **E2E Automation Testing**: Written in Playwright, the automated suite launches a headless browser, fills out a PCM user profile, triggers predictions, and asserts that the compatibility card displays without traceback errors. It also tests page navigation by toggling all three tabs and verifying Plotly charts render cleanly.

| Test Case ID | Description / Input | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Toggle Stream to 'PCM' | Render Math slider; hide Bio & Acc | Math slider visible; Bio & Acc hidden | Passed |
| **TC-002** | Toggle Stream to 'PCB' | Render Biology slider; hide Math & Acc | Biology slider visible; Math & Acc hidden | Passed |
| **TC-003** | Submit empty skills | Prevent submission / show warning | Form locks multiselect validation | Passed |
| **TC-004** | Run Playwright E2E | Navigate, submit profile, render Rank #1 | E2E runs successfully, screenshots saved | Passed |
| **TC-005** | Switch Theme | Text/card backgrounds contrast clearly | CSS variables update colors dynamically | Passed |
| **TC-006** | Render Title logo | Title logo visible on all Windows browsers | Logo replaced with SVG to prevent emoji bug | Passed |

### Bug Resolution Details:
1. **Theme Compatibility Issue**: Users reported that certain card containers remained hardcoded to dark colors, making text unreadable in Light Mode. This was resolved by replacing hardcoded hex codes with Streamlit system CSS variables (such as `var(--text-color)` and `var(--secondary-background-color)`).
2. **Homepage Logo Invisibility**: On Windows-based systems running Chrome or Edge, the graduation cap emoji (`🎓`) in the title became invisible due to browser rendering bugs when combined with `-webkit-background-clip: text` gradients. This was resolved by extracting the logo into an independent inline SVG graduation cap and placing it outside the text-fill container, ensuring 100% visibility.

---

## Chapter 7: Results & Discussion
Results and discussion cover model performance, feature importances, and UI output verification.

### Model Performance Evaluation:
The RandomForest classifier pipeline was evaluated on a stratified test set. The model achieved an **overall test accuracy of 97.00%**, demonstrating that the custom preprocessors and the classifier accurately capture the structural parameters mapped in the dataset. Feature importances indicate that specific subject marks (e.g. Mathematics and Biology) and highly specialized skills (e.g. Coding and Clinical Diagnostics) have the highest relative weight in determining recommendations.

The model classification report demonstrates robust performance across all target career classes:

| Career Class | Precision | Recall | F1-Score | Support |
| :--- | :--- | :--- | :--- | :--- |
| **Biotechnologist** | 0.83 | 1.00 | 0.91 | 10 |
| **Business Administrator (MBA)** | 1.00 | 1.00 | 1.00 | 10 |
| **Chartered Accountant (CA)** | 1.00 | 1.00 | 1.00 | 9 |
| **Civil Service (IAS/IPS)** | 1.00 | 0.82 | 0.90 | 11 |
| **Data Scientist** | 0.91 | 1.00 | 0.95 | 10 |
| **Doctor (MBBS)** | 1.00 | 1.00 | 1.00 | 10 |
| **Graphic/UI-UX Designer** | 1.00 | 0.91 | 0.95 | 11 |
| **Lawyer** | 1.00 | 1.00 | 1.00 | 10 |
| **Psychologist** | 1.00 | 1.00 | 1.00 | 9 |
| **Software Engineer** | 1.00 | 1.00 | 1.00 | 10 |

### Discussion of Interface Screenshots:
- **Welcome Screen**: Appears initially, displaying a clean, centered card with an SVG graduation cap logo welcoming users and guiding them to input their details.
- **Profile Submission**: Shows the sidebar form fully populated. Sliders and drop-downs update dynamically.
- **Recommendations Card**: Renders three glowing cards representing the top 3 matches with compatibility percentages, recommended streams, and average salary packages.
- **Step-by-Step Roadmaps**: Expands to show national competitive exams, top Indian colleges, and a numbered career pathway timeline.
- **Analytics Panel**: Renders Plotly bar charts of the career distributions, a stream pie chart, and a feature importance plot.

---

## Chapter 8: Conclusion & Future Scope
This chapter summarizes project conclusions, learning outcomes, and future scope.

### Conclusion:
The AURA Career Alignment System was successfully designed, trained, and verified. By combining board exam metrics with skills and interests, AURA resolves decision ambiguity for secondary students in India. The ML pipeline achieves a high validation accuracy of 97.00%, and the Streamlit dashboard provides a premium, responsive interface that adapts seamlessly to system theme preferences. Automated Playwright testing confirms the stability of user flows.

### Key Technical Learning Outcomes:
1. Structuring heterogeneous pipelines utilizing Scikit-learn's ColumnTransformers for numerical, categorical, and multi-label text vectorization.
2. Developing highly responsive web applications using Streamlit, incorporating custom CSS injections, HTML layouts, and Plotly visualization charts.
3. Implementing automated E2E browser testing using Playwright to verify UI components, selectors, and state transitions.
4. Overcoming browser-specific rendering bugs (like text-clip emoji masking) and backend caching constraints (like model reloading).

### Future Enhancements:
- **LLM Chatbot Integration**: Incorporating a conversational AI advisor using Retrieval-Augmented Generation (RAG) to answer students' queries about colleges, study plans, and career roadmaps dynamically.
- **Mobile Application Development**: Wrapping the platform in a cross-platform mobile app (using React Native) for offline accessibility.
- **Cloud Deployment**: Host the application on AWS EC2 or Streamlit Community Cloud with OAuth authentication (Google/GitHub Sign-In) to support user profile saving.

---

## Chapter 9: References
1. Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., ... & Duchesnay, E. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12(Oct), 2825-2830.
2. McKinney, W. (2010). Data structures for statistical computing in python. *In Proceedings of the 9th Python in Science Conference* (Vol. 445, pp. 51-56).
3. Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., ... & Oliphant, T. E. (2020). Array programming with NumPy. *Nature*, 585(7825), 357-362.
4. Streamlit Documentation. (2026). *Streamlit API Reference*. Retrieved from https://docs.streamlit.io
5. Plotly Technologies Inc. (2015). *Collaborative data visualization*. Montreal, QC: Plotly.
6. Breiman, L. (2001). Random forests. *Machine learning*, 45(1), 5-32.
7. Playwright Python API Reference. (2026). *Microsoft Playwright Documentation*. Retrieved from https://playwright.dev/python/
8. Aggarwal, C. C. (2015). *Data mining: The textbook*. Springer.
9. Bishop, C. M. (2006). *Pattern recognition and machine learning*. Springer.
10. Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The elements of statistical learning: data mining, inference, and prediction*. Springer Science & Business Media.
11. CBSE Board Exam Statistics. (2025). *Ministry of Education, Government of India*. Academic Enrollment Data.
12. National Education Policy (NEP 2020). (2020). *Ministry of Human Resource Development, Government of India*.
13. Ministry of Personnel, Public Grievances and Pensions. (2025). *UPSC Civil Services Examination Guidelines*.
14. Medical Counseling Committee (MCC). (2025). *NEET-UG Admission Cutoff Reports*.
15. Institute of Chartered Accountants of India (ICAI). (2025). *CA Foundation and Intermediate Curriculum Manual*.
16. Joint Seat Allocation Authority (JoSAA). (2025). *JEE Main and Advanced Opening and Closing Ranks Report*.
17. Russell, S., & Norvig, P. (2010). *Artificial intelligence: a modern approach*. Prentice Hall.
18. Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013). *Bayesian data analysis*. CRC Press.
19. Witten, I. H., Frank, E., Hall, M. A., & Pal, C. J. (2016). *Data Mining: Practical machine learning tools and techniques*. Morgan Kaufmann.
20. Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep learning*. MIT Press.

---

## Chapter 10: Appendices
- **Installation Guide**: Detailed console setup commands.
- **Database Dump**: Summary of dataset range distributions.
- **User Manual**: Operations manual for students.

### Setup and Running Commands
1. **Install Dependencies**: `pip install -r requirements.txt`
2. **Generate dataset**: `python src/data_generator.py`
3. **Train model pipeline**: `python -m src.model`
4. **Launch web app**: `streamlit run app.py`
5. **Run tests**: `python src/test_automation.py`
"""
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(contents)
    print(f"Successfully wrote updated DOCUMENTATION.md")

if __name__ == "__main__":
    update_markdown()
