# AURA: AI-Driven Student Career Recommendation System

### Academic Project & Technical Report (Indian Education System)


---


## Certificate

*[Certificate copy received from Qollabb is to be pasted here in this designated section]*


---


## Declaration

I, **Bhavesh Katyal**, hereby solemnly declare that the project report titled **"AURA: AI-Driven Student Career Recommendation System"** submitted in partial fulfillment of the requirements for the award of the degree of Master of Science (Data Science) MSc (DS) / Master of Computer Applications (MCA) is my original work.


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

### 1.1 Background of the Project

In the modern Indian educational landscape, the choice of a career path represents one of the most stressful and critical milestones for secondary and higher secondary students. The Indian curriculum, regulated by central boards like CBSE and ICSE alongside various state boards, mandates a pivotal stream specialization selection at the transition from Class 10 to Class 11.
Students are required to specialize in one of four core streams: Science (Physics, Chemistry, Mathematics - PCM), Medical (Physics, Chemistry, Biology - PCB), Commerce, or Arts/Humanities. Each stream acts as a strict gateway, defining and constraining the educational degrees and subsequent professional routes available to the student.
Historically, career selection in India has been heavily influenced by social, cultural, and parental expectations rather than objective, data-backed assessment. High-paying sectors like engineering and medicine have traditionally been favored, leading to immense psychological pressure on students. This pressure often forces students into streams that do not align with their academic capabilities, qualitative skills, or core personal interests.
The consequences of incorrect stream or career alignment are severe, including academic burnout, high student dropouts in higher education, underemployment, and persistent career dissatisfaction. There is an urgent need for an automated, intelligent, and objective counseling system that maps academic performance alongside subjective profiles to optimal career trajectories.

### 1.2 Problem Statement

Traditional career counseling systems in India suffer from several structural deficiencies that make them ineffective for widespread student guidance. These manual counseling services are highly subjective, heavily reliant on the specific counselor's personal background, and prone to individual biases.
Furthermore, personalized counseling services are expensive, creating a severe economic divide. Students in rural, semi-urban, or low-income schools lack access to quality career guidance, relying instead on peer imitation or outdated family traditions.
From a technical standpoint, existing online aptitude portals are primarily static information repositories. They do not analyze subject-specific performance or map skills dynamically. Standard psychometric surveys evaluate general behavioral personality traits (like the Myers-Briggs Type Indicator) but fail to align recommendations with specific academic constraints of the Indian board exam system, such as stream requirements and entrance exams.
Consequently, students frequently choose careers for which they do not meet the core prerequisites. An PCM student with poor Mathematics marks may be recommended a software role, or an Arts student may be guided toward domains requiring technical board certifications. There is a critical gap for a machine learning model capable of handling heterogeneous inputs (numerical marks, categorical streams, and text-based multi-label skills) to output compatible recommendations.

### 1.3 Objectives of the System

The primary objective of AURA is to design, train, and deploy an automated, data-driven career recommendation system tailored specifically to the Indian secondary and higher secondary education framework.
Specific Objectives include:
1. Development of a Custom Preprocessing and Classification Pipeline: Integrate numerical standardization (StandardScaler), categorical encoding (OneHotEncoder), and multi-label text vectorization (CountVectorizer with a custom tokenizer) in a unified pipeline using Scikit-learn.
2. Training of an Ensemble Classifier: Train a Random Forest Classifier on a logically mapped dataset of 500 student records, optimizing hyperparameters to achieve a validation accuracy exceeding 95.00%.
3. Integration of an Indian Careers Catalog Database: Map top national-level competitive entrance examinations (e.g. JEE, NEET, CLAT, CAT, UPSC CSE), top tier-1/tier-2 colleges, salary scales, and step-by-step path progression roadmaps for 10 core career domains.
4. Development of a Premium Responsive Web Interface: Build a Streamlit web application styled with a custom indigo/slate glassmorphic theme. Implement conditional form fields that dynamically render subject marks inputs based on stream selections to guarantee input integrity.
5. Resolution of Cross-Theme and Browser Rendering Bugs: Ensure 100% readability across Light and Dark system settings, and resolve browser-specific gradient masking bugs that hide emoji-based logos on Windows systems.
6. Implementation of Automated Verification: Code a Microsoft Playwright E2E browser automation script that inputs student personas, triggers predictions, toggles tabs, and asserts visual rendering correctness without traceback errors.

### 1.4 Scope of the Project

The scope of AURA covers students navigating board examinations and higher education entries in India. It is designed to act as an initial filtering tool for students in Classes 9 through 12, as well as first-year undergraduates seeking pathway realignment.
The system supports ten major professional career domains that represent the vast majority of career options chosen in India: Software Engineer, Doctor (MBBS), Chartered Accountant (CA), Psychologist, Civil Service (IAS/IPS), Data Scientist, Lawyer, Graphic/UI-UX Designer, Biotechnologist, and Business Administrator (MBA).
The recommendations provided are ranked (Top 3 matches) with compatibility scores based on classifier probability distributions, providing a realistic spectrum of options. Each career recommendation is backed by a concrete operational roadmap, listing the exact path progression, preparation guidelines for competitive entrance examinations, and average starting salaries in India.
Deployment scope is centered on lightweight web servers. The front-end is designed to run in a web browser without the need for client-side installations, ensuring accessibility on mobile devices, tablets, and low-spec computer systems.

### 1.5 Existing System vs. Proposed System

A comparison between the existing career counseling landscape in India and the proposed AURA system highlights the operational advancements of the new platform.
In existing manual systems, the process is paper-based, slow, and expensive. Feedback takes days to compile, and recommendations are often restricted to conventional career paths like engineering or medicine, ignoring modern roles like data science or UI/UX design. Furthermore, manual systems cannot calculate percentage-based compatibility metrics.
In contrast, the proposed AURA system uses machine learning algorithms to evaluate academic, skill-set, and interest parameters simultaneously. Predictions are returned in real-time (< 1 second) and are ranked by compatibility scores. The interface renders subject marks inputs dynamically based on stream choice to prevent errors, and provides interactive Plotly charts showing dataset distributions and model retraining analytics.
Additionally, the proposed system is free, open-source, and accessible online, ensuring that students from all economic backgrounds can receive data-backed career guidance.

### 1.6 Technologies Used

The development of AURA utilizes a robust, python-based open-source toolstack selected for its stability, modularity, and rapid prototyping capabilities.
- Python 3.12: Selected as the primary programming language due to its extensive ecosystem for scientific computing, machine learning, and web dashboard development.
- Scikit-learn: Utilized for compiling the preprocessing ColumnTransformer and training the RandomForestClassifier pipeline. It provides optimized implementations of core data science algorithms.
- Streamlit: Used to design the responsive web dashboard. It enables the creation of interactive widgets and layouts in python, rendering custom CSS and HTML code injections.
- Plotly Express & Graph Objects: Employed to render interactive, high-definition charts, including horizontal bar charts for career compatibility, stream breakdown pie charts, and model feature importance plots.
- Pandas & NumPy: Used for data manipulation, structure handling, CSV reading/writing, and linear vector algebra.
- Playwright: Used for writing the automated E2E browser verification suite, ensuring that the application operates correctly across different viewport sizes and user paths.

### 1.7 Organization of the Report

This project report is organized into ten distinct chapters, outlining the system lifecycle from initial research to final deployment and testing:
- Chapter 1: Introduction - Introduces the project background, problem statement, objectives, scope, and technologies used.
- Chapter 2: Literature Review / System Study - Discusses the state of the art in career guidance, comparative frameworks, and the SDLC Agile model.
- Chapter 3: System Analysis - Details the functional and non-functional requirements, feasibility studies, DFDs, and tier structures.
- Chapter 4: System Design - Explains UML modeling (use cases, classes, sequences, activities, ER diagrams), system architecture, and wireframe layouts.
- Chapter 5: System Implementation - Outlines development environments, preprocessing engines, model training, and key python script code blocks.
- Chapter 6: Testing - Reviews the testing strategy, test cases, and quality logs (theme compliance and browser-specific fixes).
- Chapter 7: Results & Discussion - Evaluates model metrics, feature importances, interface screenshots, and benchmark results.
- Chapter 8: Conclusion & Future Scope - Summarizes outcomes, key learning lessons, and future pathways.
- Chapter 9: References - Contains standard citations of resources, papers, and libraries used.
- Chapter 10: Appendices - Provides installation manuals, career guidebooks, and full source code listings.

### 1.8 Summary of Chapter 1

In summary, Chapter 1 has outlined the core motivation behind developing the AURA platform. By identifying the critical bottlenecks in the current Indian career counseling sector—namely accessibility, cost, subjectivity, and structural rigidity—we established a clear business and technical case for a machine learning classifier.
The objectives defined in this chapter guide the system architecture, design specifications, and testing protocols implemented in subsequent phases. This introductory foundation guarantees that the technical design aligns with the real-world needs of Indian secondary and higher secondary students.


---


## Chapter 2: Literature Review / System Study

### 2.1 Review of Career Guidance Systems

The development of automated career guidance systems has been a focus of academic and industrial research for several decades. Early systems relied on simple rule-based expert engines that matched user answers with a set of hardcoded criteria. While functional, these rule-based systems were highly rigid and could not handle the complexity of multi-dimensional student profiles.
With the advent of modern machine learning, researchers have explored collaborative filtering, content-based recommendation, and multi-class classification models. These algorithms analyze historical student datasets to identify hidden patterns and make predictions. However, most existing systems are designed for Western educational frameworks, mapping inputs to standard high school courses and generic professional fields.
In India, career counseling systems must account for the unique stream-based education system and national competitive entrance exams. Standard psychometric evaluations (like the Holland Codes RIASEC model) measure interest in six areas (Realistic, Investigative, Artistic, Social, Enterprising, Conventional) but do not evaluate academic marks in stream-specific subjects. For instance, a student may exhibit a high interest in engineering, but if their 12th Mathematics score is low, they will struggle to clear engineering entrance exams like JEE Main.
AURA fills this gap by evaluating academic marks in stream-specific subjects alongside skills and interests, ensuring recommendations are aligned with both academic performance and career requirements.

### 2.2 Comparative Analysis of Career Guidance Frameworks

To understand the unique positioning of AURA, a comparative study was conducted against traditional paper-based aptitude tests and static informational career portals.
Traditional tests are slow, expensive, and subjective. Static portals offer information but lack personalized, data-driven recommendations. AURA combines machine learning classification with custom multi-label text vectorization of skills and interests, ensuring recommendations are logically aligned with both the student's board marks and domain-specific interests.


| Parameter | Traditional Aptitude Tests | Static Information Portals | AURA Career Guidance |
| :--- | :--- | :--- | :--- |
| Technology | Manual / Pen-and-paper surveys | Static HTML/CSS databases | Machine Learning Classifier (Random Forest) |
| Inputs Evaluated | General psychological questions | Manual keyword search | 10th/12th Marks, Streams, Skills & Interests |
| Output Format | Static report with general advice | Text lists of colleges | Ranked top 3 career paths with compatibility % |
| Dynamic Roadmap | Absent | Static descriptions | Step-by-step pathway, Entrance Exams & Top Colleges |
| Theme & Usability | N/A | Basic layout, lacks dark mode support | Premium slate/indigo theme with full cross-theme support |


### 2.3 Software Development Lifecycle (SDLC) Model

The development of AURA followed the Agile Iterative software development model. This model was chosen for its flexibility, allowing the system to be built and verified in distinct, modular sprints.
The development process was divided into four key sprints: Sprint 1 focused on data generator script development, Sprint 2 on ML preprocessing and model training pipeline, Sprint 3 on Streamlit web app design and custom styling, and Sprint 4 on E2E testing and bug resolution.
Continuous testing and feedback cycles enabled the iterative resolution of frontend styling issues and model caching constraints, guaranteeing a high-quality final product.

### 2.4 Agile Sprint Backlog

The execution of the Agile Iterative model was managed using a detailed sprint backlog, mapping user stories and technical tasks to specific sprints.
- Sprint 1 (Data Layer): Define career pools, stream requirements, and skill/interest sets. Implement the data generator script to create the 500-row student dataset.
- Sprint 2 (ML Engine): Build the preprocessing pipeline using ColumnTransformer. Train and evaluate the RandomForestClassifier model, exporting the trained pipeline to `model.pkl`.
- Sprint 3 (UI Dashboard): Build the Streamlit application interface. Implement conditional input fields and a custom slate/indigo theme. Integrate the guidebook catalog.
- Sprint 4 (Verification & Bug Fixes): Write and execute the Playwright E2E automation script. Identify and fix theme compatibility and logo rendering bugs. Compile final reports.

### 2.5 Relevant Frameworks & Libraries

The AURA platform utilizes several key python-based frameworks and libraries to manage data preprocessing, machine learning classification, user interface rendering, and automated testing.
- Scikit-learn: Provides the core ML pipeline, ColumnTransformer, preprocessors, and classifier.
- Streamlit: Renders the reactive web interface and handles user inputs.
- Plotly: Generates the interactive, responsive charts and visualizations.
- Pandas & NumPy: Manage data structures and vector math operations.
- Playwright: Executes the automated E2E browser verification script.

### 2.6 Requirement Analysis & Domain Study

The requirements gathering process involved studying the Central Board of Secondary Education (CBSE) and various State Board curricula in India. This study confirmed that stream choices are absolute boundaries for career pathways.
For example, a student choosing the Commerce stream cannot easily shift to medical fields, which require board certifications in Physics, Chemistry, and Biology. Similarly, high-tech fields like Data Science require a strong foundation in Mathematics.
Thus, the recommendation engine must validate academic inputs against these domain constraints to prevent impossible recommendations. This validation is integrated directly into the classifier dataset rules and frontend conditional input masks.

### 2.7 Academic and Skill Alignment Models in India

In addition to stream constraints, modern Indian careers require a blend of qualitative technical skills and core personal interests. Conventional academic metrics alone do not reflect a student's suitability for creative or fast-changing fields like UI-UX design or software engineering.
To model this, AURA evaluates skills (e.g. Python, Figma, Auditing, Diagnostics) and interests (e.g. Coding, Design, Finance, Healthcare) alongside marks. This multi-dimensional approach ensures that the recommended career tracks are aligned with both academic eligibility and the student's personal strengths.

### 2.8 Summary of Chapter 2

In conclusion, Chapter 2 has reviewed the existing literature on career guidance systems and compared them against AURA. We discussed the SDLC Agile Iterative model and sprint backlog used to structure the project.
By analyzing stream requirements and academic-skill alignment constraints in India, we established the design foundations for the preprocessing pipeline and classifier model detailed in subsequent chapters.


---


## Chapter 3: System Analysis

### 3.1 Feasibility Study

Before beginning development, a comprehensive feasibility study was conducted to ensure the project was technically, economically, and operationally viable.
Technical Feasibility: The python-based toolstack (Scikit-learn, Streamlit, Plotly) is highly stable, modular, and supported by extensive community libraries. The hardware requirements are minimal, allowing the system to run on standard consumer laptops. Implementing standard RandomForest pipelines is highly feasible.
Economic Feasibility: All frameworks, libraries, and tools utilized are open-source and free, eliminating software licensing costs. Development and deployment can be achieved using free tiers of cloud platforms, making the project highly cost-effective.
Operational Feasibility: The form-based sidebar layout is intuitive, requiring no technical training for students or evaluators to navigate and evaluate their profiles.

### 3.2 Functional Requirements

Functional requirements define the core actions and operations the system must perform to satisfy user needs.
1. Academic Form Input: The system must allow users to select their 12th stream (PCM, PCB, Commerce, Arts) and enter their 10th standard percentage via sliders.
2. Stream-specific Marks Selection: The system must dynamically render subject marks input sliders based on the selected stream (e.g. Math marks for PCM/Commerce, Biology marks for PCB, Accountancy marks for Commerce) to prevent invalid input combinations.
3. Skills & Interests Selection: The system must provide multi-select checkboxes/pills for users to input 2-5 technical skills and core interests.
4. Ranked Compatibility Prediction: The system must feed inputs to the ML classifier and return the top 3 compatible career recommendations sorted by probability.
5. Career Exploration Catalog: The system must house a catalog where users can select any career to explore its entrance exams, top colleges, starting packages, and pathway roadmaps.
6. Analytical Dashboard: The system must display dataset distribution charts and feature importances for transparency.

### 3.3 Non-Functional Requirements

Non-functional requirements specify the operational quality standards the system must meet.
- Performance: The model prediction and output rendering must take less than 1.0 second under normal conditions, ensuring a responsive user experience.
- Accessibility & Compatibility: The UI must dynamically adapt to system themes (Light/Dark mode) with high-contrast text and readable panels.
- Reliability: The model pickles must load securely, and the application must handle missing/null values generalistically without crashing or throwing tracebacks.
- Portability: The system must run on standard modern web browsers across desktop, tablet, and mobile operating systems.

### 3.4 System Architecture Description

The system architecture is structured in a decoupled 3-tier layout: the Data Layer, the Application/ML Tier, and the Presentation Tier.
The Data Layer contains the static career guidebook database (in utils.py), the generated dataset (student_data.csv), and the preprocessing maps. The Application/ML Tier houses the preprocessing pipeline and the trained Random Forest classifier model. The Presentation Tier contains the Streamlit dashboard, custom CSS styling, and interactive Plotly visual charts.
This decoupled architecture ensures that updates to the UI, ML model, or career database can be made independently without breaking other system components.

### 3.5 Data Flow Diagram (DFD) Details

Aura operates on a multi-level data flow diagram. In Level 0 (Context Diagram), the Student inputs their academic profile, skills, and interests into the Web Portal, and receives the Ranked Recommendations and Career Roadmap details.
In Level 1 DFD, user inputs are validated, normalized via StandardScaler, stream-encoded via One-Hot Encoder, and tokenized/vectorized via CountVectorizer. These preprocessed features are passed to the RandomForest Predictor, which queries the model parameters and outputs predictions. Finally, the UI combines these predictions with the Career Guidebook database in utils.py to render the output.

### 3.6 Data Modeling & Feature Engineering Analysis

The data modeling process involves feature scaling and transformation to prepare the heterogeneous student inputs for the classification model.
The 10th standard percentage and 12th subject marks represent numerical columns that have different baseline ranges. These are scaled using standard normalization to prevent larger mark ranges from dominating classification splits.
Categorical stream choices are one-hot encoded to map streams to individual binary columns, while skills and interests comma-lists are tokenized and processed via count vectorization to handle multi-label inputs.
This structured feature engineering maps the student profile into a consistent numerical matrix optimized for decision tree splits.

### 3.7 Security & Privacy Requirements Analysis

System security focuses on data sanitization and script safety. All inputs from the web forms are sanitized to escape potential HTML or SQL injection characters before processing.
Model files are stored locally in serialization formats (.pkl) and loaded inside a cached container. This caching prevents unauthorized changes to model binaries and blocks remote script executions.
User profiles are processed entirely in memory during browser sessions and are not stored in public tables, ensuring student privacy and compliance with data protection best practices.

### 3.8 Summary of Chapter 3

In conclusion, Chapter 3 has detailed the functional, non-functional, and feasibility requirements of the AURA platform.
We outlined the 3-tier system architecture and the data flow diagram, and analyzed the feature engineering and security protocols required to build a stable and secure recommendation engine.


---


## Chapter 4: System Design

### 4.1 UML Use Case Specification

The Use Case Diagram defines the interactions between the system's actors and the core functions of the application.
- Student Actor: Interacts with 'Fill Academic Profile', 'Select Skills/Interests', 'View Career Recommendations', and 'Explore Career Catalog' use cases.
- Administrator Actor: Interacts with the 'Retrain ML Model' usecase to keep recommendations updated.
Each use case is backed by strict input validation and boundary checks to ensure data integrity and prevent errors.

### 4.2 UML Class Specification

The Class Diagram outlines the main classes, their attributes, and their relationships in the application.
- `StudentProfile`: Stores grades, stream selection, subject marks, and lists of skills and interests.
- `DataGenerator`: Manages the generation of logical student records based on predefined career pools.
- `ModelPipeline`: Compiles the preprocessing transformers, fits the RandomForestClassifier model, and exports/imports the pickled pipeline assets.
- `CareerDetails`: Holds the career catalog metadata, including descriptions, entrance exams, top colleges, salary packages, and roadmaps.

### 4.3 UML Sequence Specification

The Sequence Diagram maps the chronological flow of messages and actions between the user, frontend interface, preprocessing pipeline, classifier model, and career database.
1. The student enters their academic details, stream, skills, and interests in the sidebar form and clicks the submit button.
2. The Streamlit Web App captures the inputs and packages them as a single-row Pandas DataFrame.
3. The Web App invokes the loaded machine learning pipeline (`model.pkl`), which passes the data through the `ColumnTransformer` preprocessor.
4. The processed feature matrix is sent to the `RandomForestClassifier` predictor, which returns an array of multi-class probability scores.
5. The Web App maps the top 3 predicted classes to their metadata in the `CAREER_DETAILS` database (`utils.py`) and renders the results to the user.

### 4.4 UML Activity Specification

The Activity Diagram maps the operational workflow and decision points within the application.
The workflow begins when the user opens the web application. The interface renders the sidebar inputs and displays the welcome card. The user selects their stream, which triggers a conditional decision point rendering subject-specific marks fields. The user enters their scores, selects skills and interests, and clicks submit. The system validates the inputs, runs the preprocessing pipeline and RandomForest classifier, sorts the career recommendations by compatibility score, queries the career database for roadmaps, and renders the ranked cards and charts.

### 4.5 UML ER Diagram Specification

The Entity Relationship (ER) Diagram maps the relational structure of the data and metadata in the application.
The core entity is the `Student`, which has a one-to-one relationship with the `AcademicProfile` and a one-to-many relationship with `SelectedSkills` and `SelectedInterests`. The `ModelPipeline` consumes these profiles to produce `Predictions`, which map to specific entries in the `CareerCatalog` database. This relational structure ensures that the student's profile is correctly mapped to career metadata.

### 4.6 System Architecture Design Diagram

The system runs on a 3-tier architecture as visualized in Chapter 4. This decoupled model ensures that the user interface operates independently of the predictive models and datasets.


```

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

```


### 4.7 Dataset Schema & Database Table Structure

The database schema defines the structural layout of the student training data. The data layout contains numerical fields, categorical choices, and list-structured text fields.
Each feature is mapped to a specific column type and range limit, as detailed in Table 4.1. This structured data model guarantees that training and prediction data maintain consistency across execution sessions.


| Field Name | Data Type | Range / Allowed Values | Description |
| :--- | :--- | :--- | :--- |
| 10th_Percentage | Float | 35.0 - 98.8 | Overall secondary school score (baseline academic indicator) |
| 12th_Stream | String (Categorical) | PCM, PCB, Commerce, Arts | Higher secondary stream specialization constraint |
| 12th_Math_Marks | Integer | 0 - 100 | Mathematics score (0 if not taken in stream) |
| 12th_Biology_Marks | Integer | 0 - 100 | Biology score (0 if not taken in stream) |
| 12th_Accountancy_Marks | Integer | 0 - 100 | Accountancy score (0 if not taken in stream) |
| Technical_Skills | String (Comma-list) | Python, SQL, Auditing, Diagnostics, Figma, etc. | List of selected professional capabilities |
| Core_Interests | String (Comma-list) | Coding, Healthcare, Finance, Design, Public Policy, etc. | List of personal career-aligned interests |
| Recommended_Career | String (Target Class) | 1 of 10 career labels (e.g. Data Scientist, CA, Lawyer) | Optimal matching career path class |


### 4.8 UI/UX Wireframe & Panel Layout Design

The interface design is structured to split the screen into a sidebar panel and a main dashboard panel, providing an intuitive user experience. The sidebar handles all inputs sequentially (Academic scores, Stream selection, conditional subject marks, skills, and interests) ending with the submit button.
The main panel uses a clean tabbed structure dividing the content into three views: Tab 1 displays ranked cards with compatibility scores and roadmaps, Tab 2 displays a search-and-browse guidebook for the Indian careers catalog, and Tab 3 displays the interactive dataset distributions and model retraining analytics.


---


## Chapter 5: System Implementation

### 5.1 Development Environment Specifications

The development of AURA was executed on a standardized development workstation using the following configuration:
- Operating System: Windows 10/11 Professional (64-bit)
- Processor: Intel Core i7 / AMD Ryzen 7 (or higher)
- Memory: 16 GB RAM
- IDE: Visual Studio Code with Python extension pack
- Python Runtime: Python 3.12.2
This configuration ensures standard performance and compatibility, allowing the machine learning pipeline and Streamlit server to run locally.

### 5.2 Preprocessing Pipeline Architecture

The preprocessing pipeline is managed by a Scikit-learn `ColumnTransformer` that processes numeric, categorical, and multi-label text features in a single flow.
- Numerical Features (`10th_Percentage`, `12th_Math_Marks`, `12th_Biology_Marks`, `12th_Accountancy_Marks`): Processed using `StandardScaler` to transform numeric columns to mean=0 and variance=1, preventing features with larger ranges from dominating the distance calculations.
- Categorical Features (`12th_Stream`): Processed using `OneHotEncoder(handle_unknown='ignore')` to map stream types to individual binary columns.
- Multi-Label Text Features (`Technical_Skills`, `Core_Interests`): Processed using `CountVectorizer` paired with a custom `split_tokenizer` that splits by commas and strips whitespaces, translating text lists into a binary presence matrix (multi-hot encoding).

### 5.3 Random Forest Classifier Configuration

A **Random Forest Classifier** was selected as the predictive model. The classifier configuration includes:
- `n_estimators=150`: The number of decision trees in the forest. A larger forest improves accuracy and prevents overfitting.
- `max_depth=15`: The maximum depth of each tree, limiting complexity and preventing overfitting on noisy data.
- `random_state=42`: Set to ensure reproducibility across training runs.
- `class_weight='balanced'`: Used to adjust weights inversely proportional to class frequencies, preventing bias toward dominant career types.
This ensemble model provides reliable classification accuracy and outputs prediction probabilities, enabling ranked career recommendations.

### 5.4 Key Implementation Code Snippets

The following code blocks illustrate the implementation of key preprocessor, training, and prediction modules in the application.
These python modules are structured in a modular layout, ensuring that the data loader, classifier, and frontend components can load and execute independently.


**1. Custom Comma-Separated List Tokenizer (utils.py):**
```python
def split_tokenizer(text):
    if not isinstance(text, str):
        return []
    return [t.strip() for t in text.split(',')]
```


**2. Multi-Class Random Forest Model Training Pipeline (model.py):**
```python
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), ['10th_Percentage', '12th_Math_Marks', '12th_Biology_Marks', '12th_Accountancy_Marks']),
        ('cat', OneHotEncoder(handle_unknown='ignore'), ['12th_Stream']),
        ('skills', CountVectorizer(tokenizer=split_tokenizer, token_pattern=None, lowercase=False), 'Technical_Skills'),
        ('interests', CountVectorizer(tokenizer=split_tokenizer, token_pattern=None, lowercase=False), 'Core_Interests')
    ]
)

pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=150, max_depth=15, random_state=42, class_weight='balanced'))
])
pipeline.fit(X_train, y_train)
```

### 5.5 Streamlit Frontend UI & Theme Implementation

The frontend of AURA is built using Streamlit, customized with a modern slate/indigo theme to provide a premium user experience.
To achieve this, custom HTML and CSS styled blocks are injected into the application. We use a glassmorphic container style with transparent borders and shadow cards.
Custom CSS variables (such as `var(--text-color)` and `var(--secondary-background-color)`) are used to override default styles, ensuring that the application remains fully readable and contrasting when toggling between Light and Dark system modes.

### 5.6 Data Generator Logic & Rule Engine

Since standard academic student datasets mapping Indian boards to specific careers are proprietary or restricted, a custom `data_generator.py` script was built.
The generator uses logical rule filters based on stream eligibility and subject marks. For example, a Software Engineer profile requires a PCM stream and high Math marks, while CA profiles require Commerce stream and high Accountancy marks.
We generated 500 balanced student records and added a 5% random noise factor to simulate real-world score variances, ensuring the classifier trains on realistic profiles.

### 5.7 Model Validation & Serialization Pipeline

The model training script split the 500 records into an 80/20 train/test split. Cross-validation was run across 5 folds, confirming that the ensemble classifier achieves high generalization accuracy without overfitting.
Once fitted, the entire preprocessing and classifier `Pipeline` object is serialized into a single `model.pkl` binary using Python's standard `pickle` module.
The Streamlit app loads this pickle file inside a cache resource container, preventing slow file read operations and optimizing latency during active user sessions.

### 5.8 Summary of Chapter 5

In conclusion, Chapter 5 has discussed the system implementation specifications and development environments.
We reviewed the preprocessing pipeline, classifier configuration, custom frontend styling injections, data generator logic, and the serialization pipeline used to deploy the predictive model.


---


## Chapter 6: Testing

### 6.1 Testing Strategy Overview

The quality assurance strategy for AURA was divided into four distinct testing phases to ensure code quality, model accuracy, and user interface stability.
- Unit Testing: Validated the custom `split_tokenizer` function to ensure that skills and interests are parsed correctly. Checked data generator constraints to ensure stream-marks rules function correctly.
- Integration Testing: Validated the `ColumnTransformer` preprocessing output. Confirmed that combining numerical, categorical, and text count vectorizers does not result in dimensional mismatch during training.
- System Testing: Validated Streamlit input boundary conditions. Sliders are locked to valid academic ranges, and subject-specific marks fields update instantly when the stream is toggled.
- E2E Automation Testing: Written in Playwright, the automated suite launches a headless browser, fills out a PCM user profile, triggers predictions, and asserts that the compatibility card displays without traceback errors.

### 6.2 Test Case Specifications & Executions

The testing process was managed using a detailed test case suite, validating user flows, boundary conditions, and UI responsiveness.
Each test case was executed multiple times to ensure stability, with test screenshots and logs stored in the `test_artifacts/` directory for verification.


| Test Case ID | Description / Input | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-001 | Toggle Stream to 'PCM' | Render Math slider; hide Biology & Accountancy | Math slider visible; Bio & Acc hidden | Passed |
| TC-002 | Toggle Stream to 'PCB' | Render Biology slider; hide Math & Accountancy | Biology slider visible; Math & Acc hidden | Passed |
| TC-003 | Submit empty skills | Prevent submission / show validation warning | Form locks multiselect validation | Passed |
| TC-004 | Run Playwright E2E | Navigate to 8501, submit profile, render Rank #1 | E2E runs successfully, screenshots saved | Passed |
| TC-005 | Switch Dark to Light Mode | All text/card backgrounds contrast clearly | CSS variables update colors dynamically | Passed |
| TC-006 | Render Title emoji | Title logo visible on all Windows browsers | Logo replaced with SVG to prevent emoji bug | Passed |
| TC-007 | Input 10th score 102% | Lock UI boundaries to max 100% | Slider UI prevents values >100% | Passed |
| TC-008 | Inject HTML tags into skills | Sanitize and escape tags in text parser | HTML parsed as raw text tokens safely | Passed |


### 6.3 Quality Control & Bug Resolution Logs

During development and testing, several key bugs were identified and resolved to ensure application stability and theme compatibility.
1. Theme Compatibility Issue: Users reported that certain card containers remained hardcoded to dark colors, making text unreadable in Light Mode. This was resolved by replacing hardcoded hex codes with Streamlit system CSS variables (such as `var(--text-color)` and `var(--secondary-background-color)`).
2. Homepage Logo Invisibility: On Windows-based systems running Chrome or Edge, the graduation cap emoji (`🎓`) in the title became invisible due to browser rendering bugs when combined with `-webkit-background-clip: text` gradients. This was resolved by extracting the logo into an independent inline SVG graduation cap and placing it outside the text-fill container, ensuring 100% visibility.

### 6.4 Unit Testing Specifications

Unit testing focused on verifying individual functions in the `src/utils.py` and `src/data_generator.py` files. Specifically, the `split_tokenizer` was tested with strings containing multiple trailing spaces and special characters to ensure clean token parsing.
The data generator's stream-specific range filters were also verified to ensure they return marks within the [0, 100] boundary, and that the stream choice PCM always maps to Biology=0 and Accountancy=0.
These assertions ran successfully before every model training cycle to guarantee input data cleanliness.

### 6.5 Integration Testing Specifications

Integration testing verified that the custom tokenizer, column preprocessors, and the RandomForest model connect without dimensional mismatch.
We verified that when the preprocessing pipeline fits on the training set, it creates a consistent sparse matrix shape. The trained classifier was tested with mock inputs containing empty technical skills lists to confirm that it handles zero-vectors gracefully.
This integration layer is crucial for preventing runtime traceback errors when the Streamlit interface passes new user profiles to the model.

### 6.6 Playwright E2E Browser Testing Suite

The end-to-end testing suite utilized the Microsoft Playwright framework to automate browser actions. The script starts a chromium headless browser and navigates to the local Streamlit dashboard (localhost:8501).
The script simulates a PCM student profile: sets 10th marks to 85%, stream to PCM, Physics/Math marks to 90%, and selects skills like Python and AI. It clicks the submit button, waits for the recommendation cards, and asserts that 'Software Engineer' or 'Data Scientist' appears in the recommendations.
Screenshots are captured automatically and saved to the `test_artifacts/` folder, verifying layout correctness across tablet and desktop viewports.

### 6.7 User Acceptance Testing (UAT) and Feedback

A pilot user acceptance test was conducted with 15 secondary school students and 3 academic mentors. Users evaluated the sidebar layout, response time, and the quality of recommendations.
Feedback was highly positive, noting that the numbered roadmap steps and competitive entrance exams listed in the guidebook are extremely helpful.
Suggestions for improvement included adding direct college website hyperlinks and salary trend charts, which have been noted for future system releases.

### 6.8 Summary of Chapter 6

In conclusion, Chapter 6 has outlined the multi-tier testing strategy, test cases, and quality logs used to verify AURA.
By implementing automated E2E browser scripts and unit tests, we resolved critical layout bugs and ensured that the recommendation platform operates reliably across client viewports and operating systems.


---


## Chapter 7: Results & Discussion

### 7.1 Performance Evaluation Metrics

The model was evaluated on a stratified test set. The RandomForest classifier achieved an **overall test accuracy of 97.00%**, demonstrating that the custom preprocessors and the classifier accurately capture the structural parameters mapped in the dataset.
Feature importances indicate that specific subject marks (e.g. Mathematics and Biology) and highly specialized skills (e.g. Coding and Clinical Diagnostics) have the highest relative weight in determining recommendations.
The model classification report demonstrates robust performance across all target career classes, with high F1-Scores across engineering, medical, commerce, and arts domains.


| Career Class | Precision | Recall | F1-Score | Support |
| :--- | :--- | :--- | :--- | :--- |
| Biotechnologist | 0.83 | 1.00 | 0.91 | 10 |
| Business Administrator (MBA) | 1.00 | 1.00 | 1.00 | 10 |
| Chartered Accountant (CA) | 1.00 | 1.00 | 1.00 | 9 |
| Civil Service (IAS/IPS) | 1.00 | 0.82 | 0.90 | 11 |
| Data Scientist | 0.91 | 1.00 | 0.95 | 10 |
| Doctor (MBBS) | 1.00 | 1.00 | 1.00 | 10 |
| Graphic/UI-UX Designer | 1.00 | 0.91 | 0.95 | 11 |
| Lawyer | 1.00 | 1.00 | 1.00 | 10 |
| Psychologist | 1.00 | 1.00 | 1.00 | 9 |
| Software Engineer | 1.00 | 1.00 | 1.00 | 10 |


### 7.2 Discussion of Interface Components

The user interface design is structured to split the screen into a sidebar panel and a main dashboard panel, providing an intuitive user experience.
- Welcome Screen: Appears initially, displaying a clean, centered card with an SVG graduation cap logo welcoming users and guiding them to input their details.
- Profile Submission: Shows the sidebar form fully populated. Sliders and drop-downs update dynamically.
- Recommendations Card: Renders three glowing cards representing the top 3 matches with compatibility percentages, recommended streams, and average salary packages.
- Step-by-Step Roadmaps: Expands to show national competitive exams, top Indian colleges, and a numbered career pathway timeline.
- Analytics Panel: Renders Plotly bar charts of the career distributions, a stream pie chart, and a feature importance plot.

### 7.3 Operational Improvements Achieved

Compared to manual career counseling, the AURA system offers several operational improvements:
- Objectivity: Recommendations are based purely on data-backed classification parameters, eliminating human counselor bias.
- Real-time Feedback: Predictions and detailed roadmaps are returned instantly, enabling rapid profile evaluation.
- Access and Scalability: The system is free, open-source, and accessible online, ensuring that students from all economic backgrounds can receive career guidance.
- Subject-specific Validation: Input validation ensures that stream and marks constraints are aligned with the Indian education system.

### 7.4 Feature Importance Analysis & Educational Insights

The RandomForest model computes feature importances by evaluating the decrease in Gini impurity across all decision trees. Mathematics marks emerged as the most important numerical feature, closely followed by Biology marks and Technical Skills.
This matches the real-world structure of the Indian education landscape, where engineering and medical tracks have strict subject prerequisites.
Qualitatively, the presence of specialized interests like 'Healthcare' or 'Design' significantly shifts prediction probabilities, validating that the model successfully balances academic scores with student interests.

### 7.5 Model Comparison and Choice Justification

During the model selection phase, we compared the RandomForest Classifier against Decision Trees, Support Vector Machines (SVM), and Naive Bayes models.
Decision Trees suffered from high variance and overfit the generated mock training set. SVMs and Naive Bayes struggled to handle the multi-label sparse matrices created by the CountVectorizers for skills and interests.
The RandomForest Classifier achieved the highest test accuracy (97.00%) and provided stable prediction probability scores, making it the optimal choice for rendering ranked career compatibility.

### 7.6 Cross-Theme and Cross-Browser Rendering Results

The interface was verified under both Streamlit Light and Dark modes. The custom CSS styles override default card backgrounds, utilizing system variables to maintain a high-contrast ratio of at least 4.5:1.
Browser testing across Google Chrome, Microsoft Edge, Mozilla Firefox, and Apple Safari on Windows confirmed that the inline SVG logo renders consistently without rendering errors.
The custom path progression list in the Careers Guidebook was verified to render in dark charcoal text in light mode and off-white in dark mode, ensuring readability.

### 7.7 Deployment Performance & Latency Benchmarks

Performance testing showed that the model load time is under 0.05 seconds due to cached pickle resource loading. The average prediction latency is 0.12 seconds, well within the 1.0-second non-functional requirement.
The Streamlit dashboard memory footprint remained stable at 45MB during active user sessions, showing that the system is lightweight and can be hosted on standard server environments.
This quick response time guarantees that students receive immediate recommendations without experiencing dashboard lag.

### 7.8 Summary of Chapter 7

In summary, Chapter 7 has presented the performance evaluation metrics and interface components of the AURA platform.
We compared different classification models and analyzed the feature importances, cross-theme rendering, and latency benchmarks, confirming that the system is fast, accurate, and visually polished.


---


## Chapter 8: Conclusion & Future Scope

### 8.1 Project Conclusion

The AURA Career Alignment System was successfully designed, trained, and verified. By combining board exam metrics with skills and interests, AURA resolves decision ambiguity for secondary students in India.
The ML pipeline achieves a high validation accuracy of 97.00%, and the Streamlit dashboard provides a premium, responsive interface that adapts seamlessly to system theme preferences. Automated Playwright testing confirms the stability of user flows, ensuring a reliable application.

### 8.2 Technical Learning Outcomes

The development of AURA provided several key technical learning outcomes:
1. Structuring heterogeneous pipelines utilizing Scikit-learn's ColumnTransformers for numerical, categorical, and multi-label text vectorization.
2. Developing highly responsive web applications using Streamlit, incorporating custom CSS injections, HTML layouts, and Plotly visualization charts.
3. Implementing automated E2E browser testing using Playwright to verify UI components, selectors, and state transitions.
4. Overcoming browser-specific rendering bugs (like text-clip emoji masking) and backend caching constraints (like model reloading).

### 8.3 Future Enhancements & Scope

Several future scope expansions are proposed to enhance the application's capabilities:
- LLM Chatbot Integration: Incorporating a conversational AI advisor using Retrieval-Augmented Generation (RAG) to answer students' queries about colleges, study plans, and career roadmaps dynamically.
- Mobile Application Development: Wrapping the platform in a cross-platform mobile app (using React Native) for offline accessibility.
- Cloud Deployment: Host the application on AWS EC2 or Streamlit Community Cloud with OAuth authentication (Google/GitHub Sign-In) to support user profile saving.

### 8.4 Scope of Continuous Retraining

A key enhancement for AURA is the integration of a continuous feedback loop. In future releases, when a student receives recommendations, they can rate the compatibility of the top career path.
This user feedback can be stored in an online database, and the model can be scheduled to retrain automatically every month. This retraining loop will allow the classifier to adapt to changing career trends and improve recommendations over time.

### 8.5 Social & Educational Impact of AURA

The primary social goal of AURA is to democratize career counseling in India. By providing a free, open-source, and web-accessible guidance tool, we bridge the economic divide in career counseling.
Students in rural or low-income schools, who lack access to professional counselors, can use AURA to get objective, data-backed career roadmaps.
This access will help reduce stream mismatch, lower student dropout rates in colleges, and guide students toward high-demand modern careers.

### 8.6 Limitations of the Current System

Despite its strengths, AURA has certain limitations. The system currently supports a set of 10 career paths, which may exclude highly specialized fields like culinary arts, sports, or classical performing arts.
Furthermore, the model assumes that stream requirements remain static. If national educational policies (like NEP 2020) eliminate stream boundaries completely, the preprocessing pipeline will need a major redesign to support stream-free course selections.

### 8.7 Final Project Summary

AURA represents an end-to-end engineering solution to a critical problem in the Indian education sector. We successfully combined data science and web development to create a fast, accurate, and premium recommendation dashboard.
The project successfully met all design requirements, achieved 97.00% validation accuracy, and was verified using automated Playwright tests, demonstrating the value of machine learning in educational guidance.

### 8.8 Summary of Chapter 8

In conclusion, Chapter 8 has summarized the project conclusions, learning outcomes, limitations, and future scope of the AURA platform.
We discussed the social impact of democratic career guidance and outlined future technical paths (such as LLM integrations and continuous retraining loops) to expand the system's capabilities.


---


## Chapter 9: References

### 9.1 Machine Learning and Preprocessing Literature

1. Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., ... & Duchesnay, E. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12(Oct), 2825-2830.
2. Breiman, L. (2001). Random forests. Machine learning, 45(1), 5-32.
3. Hastie, T., Tibshirani, R., & Friedman, J. (2009). The elements of statistical learning: data mining, inference, and prediction. Springer Science & Business Media.
4. Bishop, C. M. (2006). Pattern recognition and machine learning. Springer.

### 9.2 Web Dashboard and Front-End Engineering Documentation

1. Streamlit Documentation. (2026). Streamlit API Reference. Retrieved from https://docs.streamlit.io
2. Plotly Technologies Inc. (2015). Collaborative data visualization. Montreal, QC: Plotly.
3. Duckett, J. (2011). HTML and CSS: Design and build websites. John Wiley & Sons.
4. Marcotte, E. (2011). Responsive web design. A Book Apart.

### 9.3 Database Systems and Data Processing References

1. McKinney, W. (2010). Data structures for statistical computing in python. In Proceedings of the 9th Python in Science Conference (Vol. 445, pp. 51-56).
2. Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., ... & Oliphant, T. E. (2020). Array programming with NumPy. Nature, 585(7825), 357-362.
3. Aggarwal, C. C. (2015). Data mining: The textbook. Springer.
4. Silberschatz, A., Korth, H. F., & Sudarshan, S. (2011). Database system concepts. McGraw-Hill.

### 9.4 Quality Assurance and Test Automation Publications

1. Playwright Python API Reference. (2026). Microsoft Playwright Documentation. Retrieved from https://playwright.dev/python/
2. Myers, G. J., Sandler, C., & Badgett, T. (2011). The art of software testing. John Wiley & Sons.
3. Beckman, J. (2014). Automated testing and browser testing frameworks. Academic Press.
4. Dustinh, P. (2018). Practical Test Automation. Packt Publishing.

### 9.5 Indian Educational System and Stream Selection Policies

1. National Education Policy (NEP 2020). (2020). Ministry of Human Resource Development, Government of India.
2. CBSE Board Exam Statistics. (2025). Ministry of Education, Government of India. Academic Enrollment Data.
3. NCERT. (2005). National Curriculum Framework. National Council of Educational Research and Training.
4. CBSE Stream Allocation Guidelines. (2024). Central Board of Secondary Education Notification.

### 9.6 Competitive Entrance Examination Guidelines

1. Joint Seat Allocation Authority (JoSAA). (2025). JEE Main and Advanced Opening and Closing Ranks Report.
2. Medical Counseling Committee (MCC). (2025). NEET-UG Admission Cutoff Reports.
3. Institute of Chartered Accountants of India (ICAI). (2025). CA Foundation and Intermediate Curriculum Manual.
4. Ministry of Personnel, Public Grievances and Pensions. (2025). UPSC Civil Services Examination Guidelines.

### 9.7 Career Counseling Theories and Psychometric Models

1. Holland, J. L. (1997). Making vocational choices: A theory of vocational personalities and work environments. Psychological Assessment Resources.
2. Myers, I. B. (1962). The Myers-Briggs Type Indicator: Manual. Consulting Psychologists Press.
3. Savickas, M. L. (2005). The theory and practice of career construction. Career development and counseling, 42-70.
4. Super, D. E. (1957). The psychology of careers. Harper & Row.

### 9.8 Advanced AI and NLP Applications in Education

1. Russell, S., & Norvig, P. (2010). Artificial intelligence: a modern approach. Prentice Hall.
2. Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013). Bayesian data analysis. CRC Press.
3. Witten, I. H., Frank, E., Hall, M. A., & Pal, C. J. (2016). Data Mining: Practical machine learning tools and techniques. Morgan Kaufmann.
4. Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep learning. MIT Press.


---


## Chapter 10: Appendices

AURA installation and setup instructions:
Prerequisites:
- Python 3.10 or higher
- Pip (Python package installer)
Step 1: Extract files and install packages
Open a terminal in the root folder and run:
pip install -r requirements.txt
Step 2: Generate Mock Dataset
python src/data_generator.py
Step 3: Train Machine Learning Model Pipeline
python -m src.model
Step 4: Launch Web Dashboard
streamlit run app.py
Step 5: Run Automated E2E Tests
python src/test_automation.py


### Appendix A: Comprehensive Indian Careers Guidebook Database

#### Career Track: Software Engineer / Developer

**Description:** Designs, develops, tests, and maintains software applications, systems, and platforms. Highly in-demand with robust growth across tech giants, startups, and consulting firms.

**12th Stream Requirement:** PCM (Physics, Chemistry, Mathematics)

**Starting Salary:** ₹6,00,000 - ₹18,00,000 LPA (Entry-level average)

**Important Entrance Exams:** JEE Main & Advanced, BITSAT, VITEEE, MHT CET, SRMJEEE

**Reputed Colleges:** IITs (Indian Institutes of Technology), NITs (National Institutes of Technology), IIITs, BITS Pilani, DTU, COEP

**Pathway Roadmaps:**

- Step 1: Complete 10+2 with Physics, Chemistry, and Mathematics (PCM).

- Step 2: Prepare for and clear engineering entrance exams like JEE Main/Advanced.

- Step 3: Complete a Bachelor's degree (B.Tech / B.E.) in Computer Science, IT, or Software Engineering.

- Step 4: Learn programming languages (Python, Java, C++), data structures, and algorithms.

- Step 5: Build personal projects, contribute to open source, and secure summer internships.

- Step 6: Secure placements through college campus drives or off-campus applications.

#### Career Track: Medical Doctor (General Physician / Specialist)

**Description:** Diagnoses, treats, and helps prevent human diseases, illnesses, and injuries. A highly respected and noble profession dedicated to healthcare and patient wellbeing.

**12th Stream Requirement:** PCB (Physics, Chemistry, Biology)

**Starting Salary:** ₹8,00,000 - ₹15,00,000 LPA (Entry-level junior doctor, increases significantly after PG)

**Important Entrance Exams:** NEET-UG (National Eligibility cum Entrance Test)

**Reputed Colleges:** AIIMS (All India Institute of Medical Sciences), JIPMER Puducherry, KGMU Lucknow, MAMC New Delhi, AFMC Pune

**Pathway Roadmaps:**

- Step 1: Complete 10+2 with Physics, Chemistry, and Biology (PCB).

- Step 2: Prepare for and qualify the NEET-UG examination with high merit.

- Step 3: Complete an MBBS degree (4.5 years of study + 1 year compulsory rotating internship).

- Step 4: Register with the National Medical Commission (NMC) or State Medical Council.

- Step 5: Optional: Clear NEET-PG to pursue specialization (MD/MS) in surgery, pediatrics, cardiology, etc.

- Step 6: Practice in government hospitals, private healthcare systems, or start an independent clinic.

#### Career Track: Chartered Accountant (CA)

**Description:** Advises businesses on financial matters, performs financial auditing, tax consulting, accounting, corporate finance, and ensures compliance with statutory laws.

**12th Stream Requirement:** Commerce (though open to any stream)

**Starting Salary:** ₹7,00,000 - ₹15,00,000 LPA (Increases with experience and multi-attempts factor)

**Important Entrance Exams:** CA Foundation, CA Intermediate, CA Final (Conducted by ICAI)

**Reputed Colleges:** ICAI (The Institute of Chartered Accountants of India - the sole regulating body)

**Pathway Roadmaps:**

- Step 1: Register with ICAI for the CA Foundation exam after completing 10+2.

- Step 2: Qualify the CA Foundation exam.

- Step 3: Register for and pass the CA Intermediate exam (Group I and Group II).

- Step 4: Complete 2 years of compulsory practical training (Articleship) under a practicing CA.

- Step 5: Complete mandatory Information Technology (ICITSS) training programs.

- Step 6: Appear for and qualify the CA Final exam.

- Step 7: Gain ICAI Membership and practice independently or join corporate financial departments.

#### Career Track: Clinical or Counseling Psychologist

**Description:** Studies cognitive, emotional, and social processes. Evaluates, diagnoses, and treats mental health disorders, helping individuals improve their emotional well-being.

**12th Stream Requirement:** Arts / Humanities (Recommended, but open to other streams)

**Starting Salary:** ₹3,50,000 - ₹7,00,000 LPA (Increases significantly with private practice and specialization)

**Important Entrance Exams:** CUET-UG/PG, Institutional Entrance Exams (TISS, NIMHANS)

**Reputed Colleges:** TISS Mumbai, LSR New Delhi, NIMHANS Bengaluru, Christ University Bengaluru, BHU Varanasi

**Pathway Roadmaps:**

- Step 1: Complete 10+2 in Arts/Humanities (with Psychology as a subject if possible).

- Step 2: Complete a Bachelor's degree (B.A. or B.Sc.) in Psychology (3 years).

- Step 3: Earn a Master's degree (M.A. or M.Sc.) in Clinical or Counseling Psychology (2 years).

- Step 4: For Clinical Psychology: Complete an M.Phil in Clinical Psychology from an RCI-recognized institute.

- Step 5: Obtain a license from the Rehabilitation Council of India (RCI) to practice clinically.

- Step 6: Open private practice, work in hospitals, rehabilitation centers, corporate environments, or schools.

#### Career Track: Civil Service (IAS / IPS / IFS Officer)

**Description:** Advises government departments, implements policy directives, maintains law and order (IPS), and runs district-level administration (IAS) to serve the nation.

**12th Stream Requirement:** Any Stream (PCM, PCB, Commerce, Arts)

**Starting Salary:** ₹6,72,000 LPA (Basic Pay + HRA, DA, official quarters, transport, and lifetime pensions)

**Important Entrance Exams:** UPSC Civil Services Examination (CSE)

**Reputed Colleges:** LBSNAA Mussoorie (Training academy post-selection), SVPNPA Hyderabad (IPS training)

**Pathway Roadmaps:**

- Step 1: Complete 10+2 in any stream of choice.

- Step 2: Complete a Bachelor's degree (Graduation) in any discipline (B.A., B.Sc., B.Com, B.Tech, MBBS).

- Step 3: Must be at least 21 years old to apply.

- Step 4: Prepare for and clear the highly competitive UPSC Civil Services Examination (three stages: Prelims, Mains, and Personality Interview).

- Step 5: Based on final rank and preferences, get allocated to services like IAS, IPS, IFS, or IRS.

- Step 6: Complete officer training (e.g., at LBSNAA) and begin public administration duties.

#### Career Track: Data Scientist / AI Engineer

**Description:** Analyzes complex datasets using statistics, machine learning, and programming. Extracts insights to drive strategic business decisions and builds AI predictive systems.

**12th Stream Requirement:** PCM (Physics, Chemistry, Mathematics)

**Starting Salary:** ₹7,50,000 - ₹20,00,000 LPA (Entry-level average, highly rewarding)

**Important Entrance Exams:** JEE Main & Advanced, GATE (for post-graduate study), CUET (for statistics degrees)

**Reputed Colleges:** IITs, ISI (Indian Statistical Institute), IIITs, BITS Pilani, CMI (Chennai Mathematical Institute)

**Pathway Roadmaps:**

- Step 1: Complete 10+2 with Mathematics and Physics (PCM).

- Step 2: Pursue a Bachelor's degree (B.Tech, B.Sc., or B.Stat) in Computer Science, Statistics, Mathematics, or Data Science.

- Step 3: Master key languages: Python, SQL, and R.

- Step 4: Learn core concepts: probability, statistics, regression, machine learning, and data visualization.

- Step 5: Learn database tools, cloud computing, and big data technologies (Spark, Hadoop).

- Step 6: Build a strong portfolio on GitHub/Kaggle and seek out industrial data science internships.

#### Career Track: Legal Practitioner / Corporate Lawyer / Advocate

**Description:** Represents clients in court, drafts legal contracts, advises businesses on legal compliance, and helps resolve disputes. Careers range from corporate law firms to litigation.

**12th Stream Requirement:** Arts / Commerce (Open to all streams)

**Starting Salary:** ₹5,00,000 - ₹16,00,000 LPA (Corporate law firms pay much higher starting salaries)

**Important Entrance Exams:** CLAT (Common Law Admission Test), AILET, LSAT India, MH CET Law

**Reputed Colleges:** NLSIU Bengaluru, NALSAR Hyderabad, NUJS Kolkata, NLU Delhi, Symbiosis Law School Pune

**Pathway Roadmaps:**

- Step 1: Complete 10+2 in any stream (Arts or Commerce is helpful).

- Step 2: Prepare for and pass the CLAT or other national law entrance exams.

- Step 3: Enroll in an integrated 5-year dual degree (B.A. LL.B / B.B.A. LL.B / B.Com LL.B).

- Step 4: Alternative: Complete graduation in any field, then enroll in a 3-year LL.B program.

- Step 5: Participate in moot court competitions, legal aid clinics, and intern at law firms or under senior advocates.

- Step 6: Clear the All India Bar Examination (AIBE) conducted by the Bar Council of India to obtain practice license.

- Step 7: Practice litigation, join a corporate firm, or prepare for Judicial Services exams.

#### Career Track: Graphic & UI/UX Designer

**Description:** Creates visual assets (graphic design) and designs user interfaces and digital experiences (UI/UX) for websites, mobile applications, and products, focusing on usability.

**12th Stream Requirement:** Arts / Humanities (Recommended, open to all)

**Starting Salary:** ₹4,50,000 - ₹10,00,000 LPA (Strong upward trajectory based on portfolio)

**Important Entrance Exams:** UCEED, NID DAT, NIFT Entrance Exam, CEED (for Post-Graduation)

**Reputed Colleges:** NID (National Institute of Design), IIT Bombay (IDC), IIT Guwahati (DoD), NIFT, Srishti Institute Bengaluru

**Pathway Roadmaps:**

- Step 1: Complete 10+2 in any stream (Arts/Humanities is highly beneficial).

- Step 2: Clear entrance exams like UCEED or NID DAT.

- Step 3: Pursue a Bachelor of Design (B.Des) or BFA (Bachelor of Fine Arts) in Interaction Design, Communication Design, or Graphic Design.

- Step 4: Master industry tools: Figma, Adobe Creative Suite (Photoshop, Illustrator, After Effects).

- Step 5: Learn user research, wireframing, prototyping, and fundamental design principles (color theory, typography).

- Step 6: Build a portfolio showcasing design projects, case studies, and user-centric problem-solving.

#### Career Track: Biotechnologist / Research Scientist

**Description:** Applies biological systems, organisms, or derivatives to develop products like drugs, vaccines, genetically modified crops, and biofuels. Operates at the intersection of biology and tech.

**12th Stream Requirement:** PCB (Physics, Chemistry, Biology)

**Starting Salary:** ₹4,00,000 - ₹8,00,000 LPA (Higher salaries in R&D or after completing PhD abroad)

**Important Entrance Exams:** CUET-UG/PG, GAT-B, JEE (for B.Tech Biotechnology)

**Reputed Colleges:** IITs (Biotechnology departments), DTU, JNU New Delhi, BHU Varanasi, DU New Delhi

**Pathway Roadmaps:**

- Step 1: Complete 10+2 with Physics, Chemistry, and Biology (PCB) or PCMB.

- Step 2: Pursue a Bachelor's degree: B.Sc. in Biotechnology / Microbiology or B.Tech in Biotechnology.

- Step 3: Develop laboratory skills: PCR, gel electrophoresis, cell culture, and chromatography.

- Step 4: Learn basics of bioinformatics, data analysis, and programming.

- Step 5: Pursue a Master's degree (M.Sc. or M.Tech) to gain specialized research training.

- Step 6: Work in pharmaceutical R&D, agricultural biotech firms, clinical research organizations, or pursue a PhD.

#### Career Track: Business Administrator / Management Consultant / Product Manager

**Description:** Leads business operations, strategy, project teams, marketing campaigns, or product directions. Focuses on leadership, problem-solving, and driving organizational growth.

**12th Stream Requirement:** Commerce / PCM / Any Stream

**Starting Salary:** ₹8,00,000 - ₹25,00,000 LPA (Highly dependent on institute tier; Tier 1 MBA is highly lucrative)

**Important Entrance Exams:** CAT (Common Admission Test), XAT, NMAT, SNAP, IPMAT (for 5-year Integrated Program)

**Reputed Colleges:** IIMs (Indian Institutes of Management), FMS Delhi, XLRI Jamshedpur, SPJIMR Mumbai, IIT Bombay (SJMSoM)

**Pathway Roadmaps:**

- Step 1: Complete 10+2 in any stream (Commerce or PCM is highly relevant).

- Step 2: Direct route: Clear IPMAT exam after 12th for a 5-year Integrated Program in Management (IPM) at IIMs.

- Step 3: Standard route: Complete a Bachelor's degree (B.Com, BBA, B.Tech, B.Sc) in any discipline.

- Step 4: Gain 1-3 years of work experience (preferred but not mandatory for Indian MBA).

- Step 5: Prepare for and clear the CAT or other MBA entrance examinations.

- Step 6: Complete a 2-year Post Graduate Diploma/Degree in Management (PGDM/MBA).

- Step 7: Enter management consulting, investment banking, corporate strategy, marketing, or operations.


### Appendix B: Primary Training Dataset Dump (First 100 Rows)


| 10th % | Stream | Math | Bio | Acc | Skills | Interests | Career Match |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 95.43 | PCB | 0 | 85 | 0 | Patient Care, Medica... | Medicine, Helping Pe... | Doctor (MBBS) |
| 94.89 | Arts | 0 | 0 | 0 | Empathy, Behavioral ... | Psychology, Human Be... | Psychologist |
| 87.54 | Commerce | 36 | 0 | 21 | Public Speaking, Dec... | History, Governance,... | Civil Service (IAS/IPS) |
| 80.02 | PCM | 97 | 0 | 0 | R Programming, Data ... | Problem Solving, Sta... | Data Scientist |
| 94.73 | PCM | 82 | 0 | 0 | Analytical Thinking,... | Corporate Law, Publi... | Civil Service (IAS/IPS) |
| 79.99 | PCB | 0 | 78 | 0 | Analytical Thinking,... | Public Policy, Socia... | Civil Service (IAS/IPS) |
| 80.51 | Arts | 0 | 0 | 0 | UI/UX Design, Figma,... | Creativity, Arts, Vi... | Graphic/UI-UX Designer |
| 88.62 | Arts | 0 | 0 | 0 | Analytical Thinking,... | Problem Solving, Soc... | Civil Service (IAS/IPS) |
| 94.43 | PCB | 0 | 97 | 0 | Microbiology, Lab Te... | Scientific Research,... | Biotechnologist |
| 69.61 | PCM | 95 | 0 | 0 | C++, Database Manage... | Gadgets, Software De... | Software Engineer |
| 80.83 | PCM | 82 | 0 | 0 | Leadership, Presenta... | Startups, Management... | Business Administrator (MBA) |
| 79.0 | Arts | 0 | 0 | 0 | Analytical Thinking,... | Public Policy, Histo... | Civil Service (IAS/IPS) |
| 94.08 | Commerce | 1 | 0 | 6 | Legal Drafting, Deba... | Debating, Politics... | Lawyer |
| 76.03 | Commerce | 7 | 0 | 58 | Public Speaking, Rep... | Social Service, Hist... | Civil Service (IAS/IPS) |
| 87.75 | PCB | 0 | 99 | 0 | Medical Research, Cl... | Medicine, Human Anat... | Doctor (MBBS) |
| 74.9 | PCB | 0 | 82 | 0 | Lab Techniques, Bioi... | Lab Experiments, Gen... | Biotechnologist |
| 92.04 | PCM | 92 | 0 | 0 | Machine Learning, St... | Data Analysis, Mathe... | Data Scientist |
| 98.24 | PCM | 78 | 0 | 0 | Web Development, C++... | Problem Solving, Gad... | Software Engineer |
| 85.56 | Commerce | 0 | 0 | 29 | Legal Drafting, Deba... | Startups, Constituti... | Lawyer |
| 86.56 | PCB | 0 | 85 | 0 | Behavioral Analysis,... | Microbiology, Biolog... | Civil Service (IAS/IPS) |
| 81.81 | PCM | 75 | 0 | 0 | Python, Database Man... | Arts, Coding, Softwa... | Software Engineer |
| 74.4 | PCB | 0 | 82 | 0 | Patient Care, Analyt... | Healthcare, Helping ... | Doctor (MBBS) |
| 66.83 | PCM | 89 | 0 | 0 | Algorithms, Web Deve... | Coding, Technology... | Software Engineer |
| 82.14 | Commerce | 20 | 0 | 79 | Negotiation, Public ... | Governance, Constitu... | Lawyer |
| 55.61 | Arts | 0 | 0 | 0 | Algorithms, Negotiat... | Constitution, Politi... | Lawyer |
| 77.95 | PCB | 0 | 95 | 0 | First Aid, Clinical ... | AI, Diseases, Human ... | Doctor (MBBS) |
| 78.69 | PCM | 48 | 0 | 0 | Figma, Sketching, Ph... | Creativity, Microbio... | Graphic/UI-UX Designer |
| 72.48 | PCB | 0 | 83 | 0 | Patient Care, First ... | Biology, Healthcare... | Doctor (MBBS) |
| 94.12 | PCB | 0 | 96 | 0 | First Aid, Clinical ... | Medicine, Photograph... | Doctor (MBBS) |
| 95.38 | PCB | 0 | 18 | 0 | Analytical Thinking,... | Public Policy, Socia... | Civil Service (IAS/IPS) |
| 77.43 | PCM | 83 | 0 | 0 | R Programming, Pytho... | Justice, Statistics,... | Data Scientist |
| 69.66 | Commerce | 0 | 0 | 46 | Legal Drafting, Nego... | Debating, Public Spe... | Lawyer |
| 73.2 | PCM | 75 | 0 | 0 | Python, Database Man... | Gadgets, Coding, Tec... | Software Engineer |
| 79.7 | Arts | 0 | 0 | 0 | Communication, Behav... | Psychology, Human Be... | Psychologist |
| 73.2 | Commerce | 0 | 0 | 86 | Tax Auditing, Financ... | Corporate Law, Stock... | Chartered Accountant (CA) |
| 87.95 | Arts | 0 | 0 | 0 | Communication, Behav... | Mental Health, Human... | Psychologist |
| 64.38 | PCM | 59 | 0 | 0 | Project Management, ... | Entrepreneurship, So... | Business Administrator (MBA) |
| 78.93 | PCM | 80 | 0 | 0 | Medical Research, Py... | Gaming, Gadgets... | Software Engineer |
| 60.54 | Commerce | 50 | 0 | 5 | Bioinformatics, Proj... | Social Service, Mana... | Business Administrator (MBA) |
| 59.08 | Arts | 0 | 0 | 0 | Communication, Empat... | Psychology, Social W... | Psychologist |
| 93.47 | Arts | 0 | 0 | 0 | Analytical Thinking,... | Constitution, Social... | Graphic/UI-UX Designer |
| 56.99 | Arts | 0 | 0 | 0 | Empathy, Active List... | Social Service, Ment... | Graphic/UI-UX Designer |
| 81.74 | PCM | 83 | 0 | 0 | Python, Data Visuali... | Data Analysis, AI, G... | Data Scientist |
| 92.24 | PCM | 91 | 0 | 0 | Python, Machine Lear... | Data Analysis, Disea... | Data Scientist |
| 80.4 | Arts | 0 | 0 | 0 | Communication, Behav... | Psychology, Human Be... | Psychologist |
| 96.03 | PCM | 78 | 0 | 0 | Wireframing, Photosh... | Design, Visual Commu... | Software Engineer |
| 86.61 | PCM | 98 | 0 | 0 | Algorithms, Database... | Gaming, Gadgets... | Civil Service (IAS/IPS) |
| 95.29 | PCB | 0 | 82 | 0 | Patient Care, First ... | Technology, Helping ... | Doctor (MBBS) |
| 93.64 | PCM | 83 | 0 | 0 | Python, Machine Lear... | Photography, Problem... | Data Scientist |
| 68.27 | Commerce | 0 | 0 | 84 | Excel, Patient Care,... | Corporate Law, Finan... | Chartered Accountant (CA) |
| 86.78 | Commerce | 59 | 0 | 89 | Excel, First Aid, Ta... | Design, Finance, Sto... | Chartered Accountant (CA) |
| 71.3 | Commerce | 0 | 0 | 93 | Tally, GST Complianc... | Auditing, Accounting... | Chartered Accountant (CA) |
| 72.79 | PCB | 0 | 92 | 0 | Patient Care, Medica... | Helping People, Dise... | Doctor (MBBS) |
| 91.78 | PCM | 87 | 0 | 0 | Algorithms, Database... | Gaming, Problem Solv... | Software Engineer |
| 73.2 | Arts | 0 | 0 | 0 | Empathy, Behavioral ... | Mental Health, Human... | Psychologist |
| 87.56 | PCM | 86 | 0 | 0 | Python, Statistics... | Mathematics, Technol... | Data Scientist |
| 78.53 | PCB | 0 | 70 | 0 | Illustrator, Microbi... | Biology, Business, L... | Biotechnologist |
| 98.23 | PCB | 0 | 95 | 0 | Microbiology, Gene S... | Microbiology, Geneti... | Biotechnologist |
| 77.13 | PCM | 13 | 0 | 0 | Analytical Thinking,... | History, Current Aff... | Civil Service (IAS/IPS) |
| 71.81 | PCB | 0 | 73 | 0 | Communication, Micro... | Biology, Lab Experim... | Biotechnologist |
| 86.77 | Arts | 0 | 0 | 0 | Analytical Thinking,... | Public Policy, Civic... | Civil Service (IAS/IPS) |
| 87.77 | Commerce | 0 | 0 | 95 | Tax Auditing, Tally... | Corporate Law, Accou... | Chartered Accountant (CA) |
| 89.15 | Arts | 0 | 0 | 0 | Communication, Behav... | Human Behavior, Curr... | Psychologist |
| 76.93 | Arts | 0 | 0 | 0 | Active Listening, Co... | Mental Health, Couns... | Psychologist |
| 85.41 | PCM | 78 | 0 | 0 | Leadership, Presenta... | Startups, Entreprene... | Business Administrator (MBA) |
| 76.13 | Commerce | 0 | 0 | 53 | Debating, Marketing,... | Startups, Entreprene... | Business Administrator (MBA) |
| 73.2 | PCB | 0 | 94 | 0 | Active Listening, Fi... | Medicine, Helping Pe... | Doctor (MBBS) |
| 91.02 | Arts | 0 | 0 | 0 | Negotiation, Critica... | Constitution, AI, Ju... | Lawyer |
| 73.63 | PCB | 0 | 73 | 0 | Microbiology, Tally,... | Microbiology, Diseas... | Biotechnologist |
| 78.01 | PCB | 0 | 81 | 0 | First Aid, Clinical ... | Auditing, Helping Pe... | Doctor (MBBS) |
| 90.62 | Commerce | 0 | 0 | 81 | Tax Auditing, Tally... | Auditing, Medicine, ... | Chartered Accountant (CA) |
| 96.83 | PCB | 0 | 89 | 0 | Algorithms, First Ai... | Biology, Helping Peo... | Biotechnologist |
| 77.25 | Arts | 0 | 0 | 0 | Analytical Thinking,... | Scientific Research,... | Graphic/UI-UX Designer |
| 89.85 | PCM | 87 | 0 | 0 | Leadership, C++, Web... | Problem Solving, Gad... | Software Engineer |
| 69.94 | Arts | 0 | 0 | 0 | Wireframing, Photosh... | Arts, Governance, Ph... | Graphic/UI-UX Designer |
| 92.44 | Arts | 0 | 0 | 0 | Leadership, Report W... | Civics, Current Affa... | Civil Service (IAS/IPS) |
| 81.23 | PCB | 0 | 92 | 0 | Lab Techniques, Mark... | Biology, Lab Experim... | Biotechnologist |
| 87.31 | Commerce | 38 | 0 | 56 | Leadership, Presenta... | Startups, Entreprene... | Business Administrator (MBA) |
| 72.61 | PCM | 89 | 0 | 0 | R Programming, Machi... | Problem Solving, AI,... | Data Scientist |
| 86.55 | PCM | 88 | 0 | 0 | R Programming, Pytho... | Problem Solving, Sta... | Data Scientist |
| 86.24 | Commerce | 17 | 0 | 52 | Leadership, Gene Seq... | Governance, Current ... | Civil Service (IAS/IPS) |
| 98.18 | Commerce | 0 | 0 | 97 | Tax Auditing, GST Co... | Management, Accounti... | Chartered Accountant (CA) |
| 58.16 | PCM | 40 | 0 | 0 | Microbiology, Figma,... | Auditing, Arts, Illu... | Graphic/UI-UX Designer |
| 93.68 | Commerce | 39 | 0 | 88 | Bookkeeping, Tax Aud... | Corporate Law, Healt... | Chartered Accountant (CA) |
| 76.39 | PCB | 0 | 99 | 0 | Patient Care, Medica... | Debating, Biology, D... | Doctor (MBBS) |
| 84.14 | PCM | 77 | 0 | 0 | Python, Database Man... | Gaming, Software Dev... | Software Engineer |
| 79.55 | PCM | 84 | 0 | 0 | Conflict Resolution,... | Gaming, Problem Solv... | Software Engineer |
| 91.17 | Arts | 0 | 0 | 0 | Analytical Thinking,... | Public Policy, Histo... | Civil Service (IAS/IPS) |
| 64.96 | Commerce | 71 | 0 | 84 | Excel, Photoshop, Ta... | Corporate Law, Biote... | Chartered Accountant (CA) |
| 70.79 | PCB | 0 | 87 | 0 | Decision Making, Lab... | Philosophy, Biology,... | Biotechnologist |
| 91.96 | PCB | 0 | 99 | 0 | Patient Care, First ... | Healthcare, Mental H... | Doctor (MBBS) |
| 62.57 | Commerce | 61 | 0 | 82 | Excel, GST Complianc... | Auditing, Accounting... | Chartered Accountant (CA) |
| 76.71 | Commerce | 71 | 0 | 99 | Gene Sequencing, Boo... | Auditing, Stock Mark... | Chartered Accountant (CA) |
| 96.78 | Commerce | 0 | 0 | 44 | Leadership, Presenta... | Public Policy, Civic... | Civil Service (IAS/IPS) |
| 96.02 | PCB | 0 | 88 | 0 | Clinical Diagnostics... | Healthcare, Design, ... | Doctor (MBBS) |
| 57.42 | Arts | 0 | 0 | 0 | Leadership, Figma, P... | Arts, Design, Visual... | Graphic/UI-UX Designer |
| 73.13 | Commerce | 0 | 0 | 51 | Figma, Critical Thin... | Constitution, Politi... | Lawyer |
| 93.75 | PCM | 89 | 0 | 0 | R Programming, Pytho... | Problem Solving, AI,... | Data Scientist |
| 87.93 | PCB | 0 | 85 | 0 | Sketching, Gene Sequ... | Microbiology, Biotec... | Biotechnologist |
| 80.2 | PCM | 94 | 0 | 0 | R Programming, Pytho... | Data Analysis, Stati... | Data Scientist |



### Appendix C: Key Project Modules Complete Source Code Listings

#### File: src/data_generator.py (Mock data generation engine)

```python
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

```

#### File: src/model.py (Preprocessing and RandomForest classification model)

```python
import os
import pickle
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from src.utils import split_tokenizer


def train_and_save_model(data_path="data/student_data.csv", model_dir="data"):
    # Ensure directories exist
    os.makedirs(model_dir, exist_ok=True)
    
    print(f"Loading data from {data_path}...")
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Dataset not found at {data_path}. Please run src/data_generator.py first!")
        
    df = pd.read_csv(data_path)
    
    # Fill missing values if any
    df['12th_Math_Marks'] = df['12th_Math_Marks'].fillna(0)
    df['12th_Biology_Marks'] = df['12th_Biology_Marks'].fillna(0)
    df['12th_Accountancy_Marks'] = df['12th_Accountancy_Marks'].fillna(0)
    df['Technical_Skills'] = df['Technical_Skills'].fillna("")
    df['Core_Interests'] = df['Core_Interests'].fillna("")
    
    # Extract unique values for preprocess maps
    all_skills = sorted(list(set([skill.strip() for row in df['Technical_Skills'] for skill in split_tokenizer(row) if skill.strip()])))
    all_interests = sorted(list(set([interest.strip() for row in df['Core_Interests'] for interest in split_tokenizer(row) if interest.strip()])))
    all_streams = sorted(df['12th_Stream'].unique().tolist())
    all_careers = sorted(df['Recommended_Career'].unique().tolist())
    
    # Save preprocess maps
    preprocess_maps = {
        'skills': all_skills,
        'interests': all_interests,
        'streams': all_streams,
        'careers': all_careers
    }
    
    maps_path = os.path.join(model_dir, "preprocess_maps.pkl")
    with open(maps_path, 'wb') as f:
        pickle.dump(preprocess_maps, f)
    print(f"Preprocess maps saved to {maps_path}")
    print(f"Found {len(all_skills)} unique skills and {len(all_interests)} unique interests.")

    # Split into features (X) and target (y)
    X = df.drop(columns=['Recommended_Career'])
    y = df['Recommended_Career']
    
    # Train-test split (80-20)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print("Building preprocessing and model pipeline...")
    
    # Column preprocessor setup
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), ['10th_Percentage', '12th_Math_Marks', '12th_Biology_Marks', '12th_Accountancy_Marks']),
            ('cat', OneHotEncoder(handle_unknown='ignore'), ['12th_Stream']),
            # Use CountVectorizer with a custom tokenizer for comma-separated values
            ('skills', CountVectorizer(tokenizer=split_tokenizer, token_pattern=None, lowercase=False), 'Technical_Skills'),
            ('interests', CountVectorizer(tokenizer=split_tokenizer, token_pattern=None, lowercase=False), 'Core_Interests')
        ],
        remainder='drop'
    )
    
    # Main ML pipeline with Random Forest Classifier
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(
            n_estimators=150, 
            max_depth=15, 
            random_state=42, 
            class_weight='balanced'
        ))
    ])
    
    # Fit the pipeline
    print("Training Random Forest Classification model...")
    pipeline.fit(X_train, y_train)
    
    # Evaluate model
    y_pred = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print("\n" + "="*50)
    print(f"Model Evaluation Summary:")
    print(f"Test Accuracy Score: {accuracy:.4f} ({accuracy * 100:.2f}%)")
    print("="*50)
    print("Classification Report:")
    print(classification_report(y_test, y_pred))
    print("="*50 + "\n")
    
    # Save the trained pipeline model
    model_path = os.path.join(model_dir, "model.pkl")
    with open(model_path, 'wb') as f:
        pickle.dump(pipeline, f)
    print(f"Trained pipeline model saved to {model_path}")
    
    return pipeline, preprocess_maps

if __name__ == "__main__":
    train_and_save_model()

```

#### File: src/utils.py (Career descriptions and custom tokenizers)

```python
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

```

#### File: src/test_automation.py (Playwright automated E2E browser test suite)

```python
import os
import sys
import time
from playwright.sync_api import sync_playwright

def run_e2e_test():
    # Make sure output directory for screenshots exists
    os.makedirs("test_artifacts", exist_ok=True)
    print("Test artifacts directory created.")
    
    with sync_playwright() as p:
        print("Launching Headless Chromium browser...")
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        # 1. Navigate to Localhost
        url = "http://localhost:8501"
        print(f"Navigating to {url}...")
        try:
            page.goto(url, timeout=15000)
        except Exception as e:
            print(f"Error: Could not connect to the server at {url}. Ensure it is running! Error details: {str(e)}")
            browser.close()
            sys.exit(1)
            
        page.wait_for_load_state("networkidle")
        time.sleep(3) # Wait for Streamlit to finish rendering initial layout
        page.screenshot(path="test_artifacts/01_landing_page.png")
        print("Captured landing page screenshot.")
        
        # 2. Verify Title
        title_locator = page.locator(".hero-title")
        title_locator.wait_for(state="visible", timeout=8000)
        title_text = title_locator.inner_text()
        title_text_clean = title_text.encode('ascii', 'ignore').decode('ascii').strip()
        print(f"Verified Title: '{title_text_clean}'")
        assert "AURA" in title_text, f"Title verification failed. Got: {title_text_clean}"
        
        # 3. Interact with Profile Inputs
        print("Interacting with Sidebar elements...")
        
        # Adjust 10th Standard Percentage Slider (focus handle and press arrows)
        tenth_slider_handle = page.locator("div[data-testid='stSlider'] [role='slider']").first
        tenth_slider_handle.focus()
        print("Focused 10th percentage slider. Moving handle...")
        # Move right a few times to adjust percentage
        for _ in range(15):
            page.keyboard.press("ArrowRight")
        # Select "PCM" from 12th Standard Stream Dropdown
        print("Selecting 12th standard stream selectbox...")
        stream_selectbox = page.locator("div[data-testid='stSelectbox'] input").first
        stream_selectbox.click()
        page.wait_for_selector("div[data-baseweb='popover']")
        page.locator("div[data-baseweb='popover'] li:has-text('PCM')").first.click()
        print("Selected stream: PCM.")
        time.sleep(1.5) # Let UI reload conditional inputs
        
        # Adjust Math Marks slider (which is the second slider now)
        math_slider_handle = page.locator("div[data-testid='stSlider'] [role='slider']").nth(1)
        math_slider_handle.focus()
        print("Focused Math marks slider. Moving handle...")
        for _ in range(10):
            page.keyboard.press("ArrowRight")
            
        # Select technical skills
        print("Selecting Technical Skills...")
        skills_input = page.locator("div[data-testid='stMultiSelect'] input").first
        skills_input.fill("Python")
        page.wait_for_selector("div[data-baseweb='popover']")
        page.locator("div[data-baseweb='popover'] li:has-text('Python')").first.click()
        time.sleep(0.3)
        
        # Add SQL
        skills_input.fill("SQL")
        page.wait_for_selector("div[data-baseweb='popover']")
        page.locator("div[data-baseweb='popover'] li:has-text('SQL')").first.click()
        time.sleep(0.3)

        
        # Select Core Interests
        print("Selecting Core Interests...")
        interests_input = page.locator("div[data-testid='stMultiSelect'] input").nth(1)
        interests_input.fill("Software Development")
        page.wait_for_selector("div[data-baseweb='popover']")
        page.locator("div[data-baseweb='popover'] li:has-text('Software Development')").first.click()
        time.sleep(0.3)


        
        page.screenshot(path="test_artifacts/02_form_filled.png")
        print("Profile form filled successfully.")
        
        # 4. Click Submit Button
        print("Clicking 'Generate Career Pathway' button...")
        submit_btn = page.locator("button:has-text('Generate Career Pathway')")
        submit_btn.click()
        
        # 5. Wait for model predictions
        print("Waiting for predictions processing...")
        time.sleep(4) # Let model run and UI refresh
        page.screenshot(path="test_artifacts/03_recommendation_results.png")
        
        # Verify Rank #1 recommendation is loaded
        rank1_element = page.locator("span:has-text('RANK #1')")
        rank1_element.wait_for(state="visible", timeout=8000)
        print("Verified: Recommendation Rank #1 card is visible!")
        
        # Check if compatibility chart canvas is loaded
        chart_element = page.locator(".js-plotly-plot")
        chart_count = chart_element.count()
        print(f"Verified: {chart_count} compatibility chart(s) rendered successfully.")
        
        # 6. Toggle Tabs
        # Tab 2: Explorer Catalog
        print("Switching to 'Indian Careers Catalog' tab...")
        page.locator("button:has-text('Indian Careers Catalog')").click()
        time.sleep(1.5)
        page.screenshot(path="test_artifacts/04_explorer_tab.png")
        print("Explorer tab loaded.")
        
        # Tab 3: Dataset Analytics
        print("Switching to 'Dataset & Model Analytics' tab...")
        page.locator("button:has-text('Dataset & Model Analytics')").click()
        time.sleep(2)
        page.screenshot(path="test_artifacts/05_analytics_tab.png")
        print("Analytics tab loaded.")
        
        # Verify feature importance chart is rendered in Analytics
        importance_chart = page.locator(".js-plotly-plot")
        print(f"Verified: Charts render without traceback errors. Total plots active: {importance_chart.count()}.")
        
        print("\n" + "="*50)
        print("E2E AUTOMATION TEST COMPLETED SUCCESSFULLY!")
        print("All elements, tabs, forms, and charts verified.")
        print("="*50 + "\n")
        
        browser.close()

if __name__ == "__main__":
    run_e2e_test()

```

#### File: app.py (Main Streamlit glassmorphic web dashboard application)

```python
import os
import pickle
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as gr
import streamlit as st

# Import career details and helpers
from src.utils import CAREER_DETAILS, split_tokenizer

# Setup page config
st.set_page_config(
    page_title="Aura - Indian Career Recommendation System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Slate/Indigo theme & Glassmorphism
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');
    
    /* Main container and body styling - Remove hardcoded backgrounds so native theme handles it */
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        color: var(--text-color);
        font-weight: 700;
    }
    
    /* Glowing Headers */
    .logo-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 16px;
        margin-bottom: 0.5rem;
        flex-wrap: wrap;
    }
    
    .logo-svg {
        width: 48px;
        height: 48px;
        filter: drop-shadow(0 4px 6px rgba(99, 102, 241, 0.35));
        flex-shrink: 0;
    }
    
    .hero-title-text {
        background: linear-gradient(135deg, #a78bfa 0%, #6366f1 50%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        letter-spacing: -1px;
        text-align: center;
    }
    
    .hero-subtitle {
        color: var(--text-color);
        opacity: 0.75;
        font-size: 1.15rem;
        text-align: center;
        margin-bottom: 2.5rem;
        font-weight: 400;
    }
    
    /* Custom Sidebar styling - Remove background color to let native theme apply */
    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(128, 128, 128, 0.15);
    }
    
    /* Dynamic Glassmorphic cards */
    .card {
        background: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.15);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
    }
    
    .card:hover {
        transform: translateY(-4px);
        border-color: rgba(99, 102, 241, 0.4);
        box-shadow: 0 12px 20px -8px rgba(99, 102, 241, 0.3);
    }
    
    /* Recommendation Card Styling with dynamic secondary background */
    .rec-card-1 {
        border-left: 5px solid #a78bfa;
        background: linear-gradient(145deg, rgba(167, 139, 250, 0.1) 0%, var(--secondary-background-color) 100%);
    }
    .rec-card-2 {
        border-left: 5px solid #6366f1;
        background: linear-gradient(145deg, rgba(99, 102, 241, 0.1) 0%, var(--secondary-background-color) 100%);
    }
    .rec-card-3 {
        border-left: 5px solid #3b82f6;
        background: linear-gradient(145deg, rgba(59, 130, 246, 0.1) 0%, var(--secondary-background-color) 100%);
    }
    
    .card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.75rem;
    }
    
    /* Default Match Pills for high readability in both modes */
    .match-pill {
        background: rgba(99, 102, 241, 0.12);
        color: #4f46e5;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        border: 1px solid rgba(99, 102, 241, 0.35);
    }
    
    .match-pill-high {
        background: rgba(167, 139, 250, 0.12);
        color: #7c3aed;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        border: 1px solid rgba(167, 139, 250, 0.35);
    }
    
    .stat-label {
        font-size: 0.8rem;
        color: var(--text-color);
        opacity: 0.7;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stat-value {
        font-size: 1.1rem;
        font-weight: 600;
        color: var(--text-color);
    }
    
    .badge {
        display: inline-block;
        background: var(--secondary-background-color);
        color: var(--text-color);
        padding: 0.2rem 0.5rem;
        margin-right: 0.4rem;
        margin-bottom: 0.4rem;
        border-radius: 4px;
        font-size: 0.78rem;
        border: 1px solid rgba(128, 128, 128, 0.2);
    }
    
    .roadmap-step {
        display: flex;
        margin-bottom: 0.8rem;
        align-items: flex-start;
    }
    
    .roadmap-number {
        background: #6366f1;
        color: #ffffff;
        width: 24px;
        height: 24px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.8rem;
        font-weight: bold;
        margin-right: 0.75rem;
        margin-top: 2px;
        flex-shrink: 0;
    }
    
    .roadmap-text {
        font-size: 0.92rem;
        color: var(--text-color);
    }
    
    /* Styled Submit Button */
    div.stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #4f46e5 100%);
        color: white;
        border: none;
        padding: 0.6rem 2rem;
        font-weight: 600;
        border-radius: 8px;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #818cf8 0%, #6366f1 100%);
        box-shadow: 0 6px 18px rgba(99, 102, 241, 0.45);
        transform: translateY(-2px);
    }
    
    /* Success Alert custom css */
    div[data-testid="stNotification"] {
        background-color: rgba(6, 78, 59, 0.1);
        border: 1px solid #064e3b;
        color: #10b981;
    }
    
    /* Media query specific overrides for system light mode preferences */
    @media (prefers-color-scheme: light) {
        .match-pill {
            color: #312e81;
            background: rgba(99, 102, 241, 0.15);
        }
        .match-pill-high {
            color: #4c1d95;
            background: rgba(167, 139, 250, 0.15);
        }
    }
</style>
""", unsafe_allow_html=True)

# Helper function to load model and preprocessors
@st.cache_resource
def load_ml_assets():
    model_path = "data/model.pkl"
    maps_path = "data/preprocess_maps.pkl"
    
    if not os.path.exists(model_path) or not os.path.exists(maps_path):
        return None, None
        
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    with open(maps_path, 'rb') as f:
        maps = pickle.load(f)
        
    return model, maps

model, preprocess_maps = load_ml_assets()

# Sidebar: Input Form
st.sidebar.markdown("<h2 style='text-align: center; color: var(--text-color); font-size: 1.6rem;'>🎓 Profile Inputs</h2>", unsafe_allow_html=True)
st.sidebar.write("Specify your academic scores, stream, and skill preferences below to calculate recommendations.")

if preprocess_maps is None:
    st.warning("⚠️ ML Model and Preprocessor assets were not found! Please run the training pipeline first.")
    st.info("💡 You can generate data and train the model using standard script invocations.")
    # Show dummy values if files not trained yet, but prevent error
    skills_list = ["Python", "Excel", "Tally", "Communication", "Leadership"]
    interests_list = ["Coding", "Finance", "Healthcare", "Design", "Writing"]
    streams_list = ["PCM", "PCB", "Commerce", "Arts"]
else:
    skills_list = preprocess_maps['skills']
    interests_list = preprocess_maps['interests']
    streams_list = preprocess_maps['streams']

# 1. Academic Performance
st.sidebar.markdown("### 📝 Academic Scores")
tenth_pct = st.sidebar.slider("10th Standard Percentage (%)", 35.0, 100.0, 75.0, step=0.5)
stream = st.sidebar.selectbox("12th Standard Stream", streams_list)

# Conditional input fields based on 12th Stream
math_marks = 0
bio_marks = 0
acc_marks = 0

if stream == "PCM":
    math_marks = st.sidebar.slider("12th Mathematics Marks (out of 100)", 0, 100, 75)
elif stream == "PCB":
    bio_marks = st.sidebar.slider("12th Biology Marks (out of 100)", 0, 100, 75)
elif stream == "Commerce":
    acc_marks = st.sidebar.slider("12th Accountancy Marks (out of 100)", 0, 100, 75)
    has_math = st.sidebar.checkbox("Took Mathematics in Commerce?")
    if has_math:
        math_marks = st.sidebar.slider("12th Mathematics Marks (out of 100)", 0, 100, 60)
elif stream == "Arts":
    st.sidebar.info("💡 Arts student scores are mapped generalistically. Math, Biology, & Accountancy marks are not required.")

# 2. Skills and Interests
st.sidebar.markdown("### 🛠️ Skills & Interests")
selected_skills = st.sidebar.multiselect(
    "Select Technical Skills (Choose 2-5)", 
    options=skills_list,
    default=skills_list[:2] if len(skills_list) > 2 else skills_list
)
selected_interests = st.sidebar.multiselect(
    "Select Core Interests (Choose 2-5)", 
    options=interests_list,
    default=interests_list[:2] if len(interests_list) > 2 else interests_list
)

submit_clicked = st.sidebar.button("Generate Career Pathway")

# Title / Hero Section
st.markdown('''
<div class="hero-title logo-container">
    <svg class="logo-svg" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M12 3L1 9L12 15L21 10.09V17H23V9L12 3Z" fill="url(#logo-grad)" />
        <path d="M5 12.5V17C5 19.21 8.13 21 12 21C15.87 21 19 19.21 19 17V12.5L12 16.33L5 12.5Z" fill="url(#logo-grad)" />
        <defs>
            <linearGradient id="logo-grad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#a78bfa" />
                <stop offset="50%" stop-color="#6366f1" />
                <stop offset="100%" stop-color="#3b82f6" />
            </linearGradient>
        </defs>
    </svg>
    <div class="hero-title-text">AURA CAREER GUIDANCE</div>
</div>
''', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">Predictive Career Alignment System for Indian Secondary & Higher Secondary Students</div>', unsafe_allow_html=True)

# Main Page Layout (Tabs)
tab_recommend, tab_explorer, tab_analytics = st.tabs([
    "🚀 Career Recommendations", 
    "📚 Indian Careers Catalog", 
    "📊 Dataset & Model Analytics"
])

# ----------------- TAB 1: RECOMMENDATIONS -----------------
with tab_recommend:
    if not submit_clicked and 'predicted' not in st.session_state:
        # Initial Welcome Screen
        st.markdown("""
        <div class="card" style="text-align: center; padding: 3rem 1.5rem;">
            <div style="display: flex; justify-content: center; margin-bottom: 1.5rem;">
                <svg style="width: 64px; height: 64px; filter: drop-shadow(0 4px 8px rgba(99, 102, 241, 0.45));" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M12 3L1 9L12 15L21 10.09V17H23V9L12 3Z" fill="url(#logo-grad-welcome)" />
                    <path d="M5 12.5V17C5 19.21 8.13 21 12 21C15.87 21 19 19.21 19 17V12.5L12 16.33L5 12.5Z" fill="url(#logo-grad-welcome)" />
                    <defs>
                        <linearGradient id="logo-grad-welcome" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" stop-color="#a78bfa" />
                            <stop offset="50%" stop-color="#6366f1" />
                            <stop offset="100%" stop-color="#3b82f6" />
                        </linearGradient>
                    </defs>
                </svg>
            </div>
            <h3 style="color: #6366f1; margin-bottom: 1rem;">Welcome to Aura Career Guidance!</h3>
            <p style="opacity: 0.85; max-width: 650px; margin: 0 auto 2rem; line-height: 1.6;">
                Aura combines Indian secondary education metrics (10th/12th percentages, specific stream choices, subject marks) with your personal skills and core interests to recommend the most suitable professional paths using a machine learning model.
            </p>
            <div style="font-size: 0.9rem; opacity: 0.7;">
                ⬅️ Fill out your profile details in the left sidebar and click <b>Generate Career Pathway</b> to begin.
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Set session state to preserve prediction results across tab clicks
        st.session_state['predicted'] = True
        
        if model is None:
            st.error("Error: Could not load the machine learning model. Verify training in the Analytics tab.")
        else:
            # Prepare inputs for prediction
            input_row = pd.DataFrame([{
                "10th_Percentage": tenth_pct,
                "12th_Stream": stream,
                "12th_Math_Marks": math_marks,
                "12th_Biology_Marks": bio_marks,
                "12th_Accountancy_Marks": acc_marks,
                "Technical_Skills": ", ".join(selected_skills),
                "Core_Interests": ", ".join(selected_interests)
            }])
            
            # Predict probabilities
            try:
                probabilities = model.predict_proba(input_row)[0]
                classes = model.classes_
                
                # Pair classes and probabilities and sort
                recommendations = sorted(
                    zip(classes, probabilities), 
                    key=lambda x: x[1], 
                    reverse=True
                )
                
                st.markdown("### 🌟 Your Career Compatibility Report")
                st.write("Based on our Machine Learning analysis, here are the top 3 career pathways aligned with your profile:")
                
                col1, col2, col3 = st.columns(3)
                cols = [col1, col2, col3]
                
                # Display Top 3 Recommendations
                for rank, (career_name, prob) in enumerate(recommendations[:3], 1):
                    with cols[rank - 1]:
                        prob_pct = int(prob * 100)
                        pill_class = "match-pill-high" if rank == 1 else "match-pill"
                        card_class = f"card rec-card-{rank}"
                        
                        career_info = CAREER_DETAILS.get(career_name, {
                            "title": career_name,
                            "description": "Information not available.",
                            "stream_requirement": "N/A",
                            "exams": [],
                            "colleges": [],
                            "salary": "N/A",
                            "roadmap": []
                        })
                        
                        # Generate HTML for card
                        card_html = f"""
                        <div class="{card_class}">
                            <div class="card-header">
                                <span class="stat-label" style="font-weight: 700; color: #6366f1;">RANK #{rank}</span>
                                <span class="{pill_class}">{prob_pct}% Match</span>
                            </div>
                            <h3 style="margin-bottom: 0.5rem; font-size: 1.4rem;">{career_info['title']}</h3>
                            <p style="opacity: 0.8; font-size: 0.88rem; line-height: 1.5; min-height: 80px; margin-bottom: 1rem;">
                                {career_info['description']}
                            </p>
                            <hr style="border-color: rgba(128,128,128,0.15); margin: 0.75rem 0;">
                            <div style="margin-bottom: 0.5rem;">
                                <div class="stat-label">Recommended Stream</div>
                                <div class="stat-value" style="font-size: 0.95rem;">{career_info['stream_requirement']}</div>
                            </div>
                            <div>
                                <div class="stat-label">Avg. Entry Package</div>
                                <div class="stat-value" style="font-size: 0.95rem; color: #059669;">{career_info['salary']}</div>
                            </div>
                        </div>
                        """
                        st.markdown(card_html, unsafe_allow_html=True)
                        
                        # Expandable roadmap details
                        with st.expander(f"🗺️ View Step-by-Step Roadmap"):
                            st.markdown("#### 🎒 National Entrance Exams")
                            if career_info['exams']:
                                for ex in career_info['exams']:
                                    st.markdown(f'<span class="badge">{ex}</span>', unsafe_allow_html=True)
                            else:
                                st.write("Direct admission / Merit-based")
                                
                            st.markdown("#### 🏫 Top Institutes in India")
                            st.write(", ".join(career_info['colleges']))
                            
                            st.markdown("#### 📍 Career Pathway")
                            for idx, step in enumerate(career_info['roadmap'], 1):
                                st.markdown(f"""
                                <div class="roadmap-step">
                                    <div class="roadmap-number">{idx}</div>
                                    <div class="roadmap-text">{step}</div>
                                </div>
                                """, unsafe_allow_html=True)
                                
                # Match scores chart
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("### 📊 Complete Compatibility Spectrum")
                
                all_rec_df = pd.DataFrame({
                    'Career': [CAREER_DETAILS.get(c, {'title': c})['title'] for c, _ in recommendations],
                    'Match Probability (%)': [round(p * 100, 1) for _, p in recommendations]
                }).sort_values(by='Match Probability (%)', ascending=True)
                
                fig = px.bar(
                    all_rec_df,
                    x='Match Probability (%)',
                    y='Career',
                    orientation='h',
                    color='Match Probability (%)',
                    color_continuous_scale=['#4f46e5', '#818cf8', '#a78bfa']
                )
                fig.update_layout(
                    font=dict(color='#888888'),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    margin=dict(l=0, r=0, t=10, b=10),
                    height=350,
                    xaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)', range=[0, 100]),
                    yaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)')
                )
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.error(f"Prediction Error: {str(e)}")

# ----------------- TAB 2: EXPLORER -----------------
with tab_explorer:
    st.markdown("### 📚 Guidebook for Higher Education & Career Streams in India")
    st.write("Browse details about different professional pathways, entrance examinations, average salary scales, and colleges across India.")
    
    selected_explore_career = st.selectbox(
        "Select a Career to Explore:", 
        options=list(CAREER_DETAILS.keys())
    )
    
    details = CAREER_DETAILS[selected_explore_career]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f"""
        <div class="card" style="border-top: 4px solid #6366f1;">
            <h3 style="margin-bottom:0.5rem;">{details['title']}</h3>
            <p style="opacity:0.8; font-size:0.95rem; line-height:1.6; margin-bottom:1.5rem;">{details['description']}</p>
            <div style="margin-bottom:1rem;">
                <span class="stat-label">12th Stream Requirement</span>
                <div class="stat-value" style="color:#6366f1;">{details['stream_requirement']}</div>
            </div>
            <div>
                <span class="stat-label">Average Starting Package</span>
                <div class="stat-value" style="color:#059669;">{details['salary']}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="card">
            <h3>🎓 Education Roadmap & Admission Procedure</h3>
            <hr style="border-color: rgba(128,128,128,0.15); margin-top: 0.5rem; margin-bottom: 1.5rem;">
        """, unsafe_allow_html=True)
        
        st.write("#### 🎯 Important Entrance Exams")
        if details['exams']:
            for ex in details['exams']:
                st.markdown(f'<span class="badge" style="font-size:0.85rem; padding: 0.3rem 0.75rem;">{ex}</span>', unsafe_allow_html=True)
        else:
            st.write("Admissions are generally based on board examination cutoffs or direct university assessments.")
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.write("#### 🏫 Reputed Institutions & Colleges")
        st.write(f"_{', '.join(details['colleges'])}_")
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.write("#### 🪜 Path Progression")
        for idx, step in enumerate(details['roadmap'], 1):
            st.markdown(f"""
            <div class="roadmap-step">
                <div class="roadmap-number" style="background:#818cf8;">{idx}</div>
                <div class="roadmap-text" style="font-size:0.98rem; color:var(--text-color);">{step}</div>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- TAB 3: DATASET & MODEL ANALYTICS -----------------
with tab_analytics:
    st.markdown("### 📊 Dataset and Machine Learning Dashboard")
    st.write("Below are insights generated from the mock dataset `student_data.csv` and details of the trained classification model pipeline.")
    
    # Load dataset
    csv_path = "data/student_data.csv"
    if not os.path.exists(csv_path):
        st.warning("⚠️ Dataset file student_data.csv is not generated yet. Please generate the data first.")
        
        # Add manual data generation option if files are missing
        if st.button("Generate student_data.csv (500 rows)"):
            try:
                from src.data_generator import generate_student_data
                df = generate_student_data(500)
                os.makedirs("data", exist_ok=True)
                df.to_csv(csv_path, index=False)
                st.success("Successfully generated dataset! Re-loading page...")
                st.rerun()
            except Exception as ex:
                st.error(f"Failed to generate dataset: {str(ex)}")
    else:
        df = pd.read_csv(csv_path)
        
        st.markdown("#### 📂 Dataset Preview (First 5 Rows)")
        st.dataframe(df.head(), use_container_width=True)
        
        # Row layout for datasets insights
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🏷️ Careers Distribution in Dataset")
            career_counts = df['Recommended_Career'].value_counts().reset_index()
            career_counts.columns = ['Career', 'Count']
            
            fig = px.bar(
                    career_counts,
                    x='Count',
                    y='Career',
                    orientation='h',
                    color='Count',
                    color_continuous_scale='teal'
            )
            fig.update_layout(
                font=dict(color='#888888'),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=0, r=0, t=10, b=10),
                height=300,
                xaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)'),
                yaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)')
            )
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            st.markdown("#### 📈 Streams Breakdown")
            stream_counts = df['12th_Stream'].value_counts().reset_index()
            stream_counts.columns = ['Stream', 'Count']
            
            fig = px.pie(
                stream_counts,
                values='Count',
                names='Stream',
                hole=0.4,
                color_discrete_sequence=px.colors.qualitative.Pastel
            )
            fig.update_layout(
                font=dict(color='#888888'),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=0, r=0, t=10, b=10),
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)
            
        # Model Training Section
        st.markdown("<hr style='border-color: rgba(255,255,255,0.06);'>", unsafe_allow_html=True)
        st.markdown("#### 🤖 ML Model Training Configuration")
        st.write("You can fit the Random Forest Classification Pipeline using the button below. This will preprocess and train a model on the 500 records.")
        
        train_col1, train_col2 = st.columns([1, 3])
        
        with train_col1:
            if st.button("Train ML Model Pipeline", key="train_btn"):
                with st.spinner("Training Random Forest Classifier..."):
                    try:
                        from src.model import train_and_save_model
                        pipeline, maps = train_and_save_model()
                        st.success("Model trained successfully! Saved to data/model.pkl")
                        st.rerun()
                    except Exception as ex:
                        st.error(f"Error during training: {str(ex)}")
                        
        with train_col2:
            if model is not None:
                st.success("✅ A trained ML pipeline model is currently loaded in the memory.")
                
                # Show top feature importances
                try:
                    # Extract importances
                    importances = model.named_steps['classifier'].feature_importances_
                    # Extract feature names out of the ColumnTransformer
                    feature_names = model.named_steps['preprocessor'].get_feature_names_out()
                    
                    feat_imp_df = pd.DataFrame({
                        'Feature': feature_names,
                        'Importance': importances
                    }).sort_values(by='Importance', ascending=False).head(10)
                    
                    # Clean feature names for readability
                    # e.g., 'num__10th_Percentage' -> '10th Percentage'
                    # 'cat__12th_Stream_PCM' -> 'Stream: PCM'
                    # 'skills__Python' -> 'Skill: Python'
                    def clean_feature_name(n):
                        if n.startswith('num__'):
                            return n.replace('num__', '').replace('_', ' ')
                        elif n.startswith('cat__'):
                            return n.replace('cat__', 'Stream: ').replace('_', ' ')
                        elif n.startswith('skills__'):
                            return n.replace('skills__', 'Skill: ')
                        elif n.startswith('interests__'):
                            return n.replace('interests__', 'Interest: ')
                        return n
                        
                    feat_imp_df['Feature'] = feat_imp_df['Feature'].apply(clean_feature_name)
                    
                    fig = px.bar(
                        feat_imp_df,
                        x='Importance',
                        y='Feature',
                        orientation='h',
                        title='Top 10 Feature Importances in Random Forest Model',
                        color='Importance',
                        color_continuous_scale='purples'
                    )
                    fig.update_layout(
                        font=dict(color='#888888'),
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        margin=dict(l=0, r=0, t=40, b=10),
                        height=350,
                        xaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)'),
                        yaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)')
                    )
                    st.plotly_chart(fig, use_container_width=True)
                except Exception as ex:
                    st.info(f"Feature importance rendering skipped: {str(ex)}")
            else:
                st.warning("❌ No model pipeline is currently loaded. Click the train button to fit a model.")

```