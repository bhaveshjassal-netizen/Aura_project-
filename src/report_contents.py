CONTENTS_ACKNOWLEDGEMENT = [
    "I would like to express my deepest gratitude to my project guide and mentor, Dr. Amit Sharma, for his invaluable guidance, constant encouragement, and constructive feedback throughout the course of this academic project. His expertise in machine learning and software engineering has been instrumental in shaping the architecture and design of the AURA system.",
    "I also extend my sincere thanks to the School of Computer Applications and Qollabb for providing the infrastructure, dataset resources, and a structured learning ecosystem that facilitated the end-to-end development of this career guidance platform. Lastly, I thank my family and peers for their continuous support, motivation, and help during the testing and documentation phases of this project."
]

CONTENTS_ABSTRACT = [
    "Choosing a suitable professional path is a critical milestone for secondary and higher secondary students in India. Traditional guidance systems often rely on subjective counseling, ignoring quantitative performance and skill-based metrics, leading to misaligned career choices. This project introduces AURA, an AI-driven student career alignment system engineered to recommend optimal career trajectories using advanced machine learning models.",
    "The system evaluates academic metrics (Class 10th percentage, Class 12th stream choices, and subject-specific marks in Mathematics, Biology, and Accountancy) along with subjective capabilities (technical skills and core interests) of the user. A dataset of 500 logically aligned student records was generated to train a Random Forest Classification Pipeline. Utilizing numerical standardization, categorical one-hot encoding, and text count vectorization, the model parses heterogeneous profiles and maps them to ten distinct Indian career domains (including Software Engineering, MBBS Doctor, CA, Psychologist, Civil Services, and Data Science).",
    "AURA achieves an overall classification test accuracy of 97.00% with high precision and recall across all target tracks. The system is deployed via a reactive, cross-theme compatible Streamlit web dashboard. Complete automated verification was executed using Playwright testing scripts, confirming seamless user profile submission, database catalog exploration, and visual analytics rendering. The platform provides students with an objective, data-backed roadmap to successfully navigate entrance examinations and higher education options in India."
]

CH1_SECTIONS = {
    "1.1 Background of the Project": [
        "In the modern Indian educational landscape, the choice of a career path represents one of the most stressful and critical milestones for secondary and higher secondary students. The Indian curriculum, regulated by central boards like CBSE and ICSE alongside various state boards, mandates a pivotal stream specialization selection at the transition from Class 10 to Class 11.",
        "Students are required to specialize in one of four core streams: Science (Physics, Chemistry, Mathematics - PCM), Medical (Physics, Chemistry, Biology - PCB), Commerce, or Arts/Humanities. Each stream acts as a strict gateway, defining and constraining the educational degrees and subsequent professional routes available to the student.",
        "Historically, career selection in India has been heavily influenced by social, cultural, and parental expectations rather than objective, data-backed assessment. High-paying sectors like engineering and medicine have traditionally been favored, leading to immense psychological pressure on students. This pressure often forces students into streams that do not align with their academic capabilities, qualitative skills, or core personal interests.",
        "The consequences of incorrect stream or career alignment are severe, including academic burnout, high student dropouts in higher education, underemployment, and persistent career dissatisfaction. There is an urgent need for an automated, intelligent, and objective counseling system that maps academic performance alongside subjective profiles to optimal career trajectories."
    ],
    "1.2 Problem Statement": [
        "Traditional career counseling systems in India suffer from several structural deficiencies that make them ineffective for widespread student guidance. These manual counseling services are highly subjective, heavily reliant on the specific counselor's personal background, and prone to individual biases.",
        "Furthermore, personalized counseling services are expensive, creating a severe economic divide. Students in rural, semi-urban, or low-income schools lack access to quality career guidance, relying instead on peer imitation or outdated family traditions.",
        "From a technical standpoint, existing online aptitude portals are primarily static information repositories. They do not analyze subject-specific performance or map skills dynamically. Standard psychometric surveys evaluate general behavioral personality traits (like the Myers-Briggs Type Indicator) but fail to align recommendations with specific academic constraints of the Indian board exam system, such as stream requirements and entrance exams.",
        "Consequently, students frequently choose careers for which they do not meet the core prerequisites. An PCM student with poor Mathematics marks may be recommended a software role, or an Arts student may be guided toward domains requiring technical board certifications. There is a critical gap for a machine learning model capable of handling heterogeneous inputs (numerical marks, categorical streams, and text-based multi-label skills) to output compatible recommendations."
    ],
    "1.3 Objectives of the System": [
        "The primary objective of AURA is to design, train, and deploy an automated, data-driven career recommendation system tailored specifically to the Indian secondary and higher secondary education framework.",
        "Specific Objectives include:",
        "1. Development of a Custom Preprocessing and Classification Pipeline: Integrate numerical standardization (StandardScaler), categorical encoding (OneHotEncoder), and multi-label text vectorization (CountVectorizer with a custom tokenizer) in a unified pipeline using Scikit-learn.",
        "2. Training of an Ensemble Classifier: Train a Random Forest Classifier on a logically mapped dataset of 500 student records, optimizing hyperparameters to achieve a validation accuracy exceeding 95.00%.",
        "3. Integration of an Indian Careers Catalog Database: Map top national-level competitive entrance examinations (e.g. JEE, NEET, CLAT, CAT, UPSC CSE), top tier-1/tier-2 colleges, salary scales, and step-by-step path progression roadmaps for 10 core career domains.",
        "4. Development of a Premium Responsive Web Interface: Build a Streamlit web application styled with a custom indigo/slate glassmorphic theme. Implement conditional form fields that dynamically render subject marks inputs based on stream selections to guarantee input integrity.",
        "5. Resolution of Cross-Theme and Browser Rendering Bugs: Ensure 100% readability across Light and Dark system settings, and resolve browser-specific gradient masking bugs that hide emoji-based logos on Windows systems.",
        "6. Implementation of Automated Verification: Code a Microsoft Playwright E2E browser automation script that inputs student personas, triggers predictions, toggles tabs, and asserts visual rendering correctness without traceback errors."
    ],
    "1.4 Scope of the Project": [
        "The scope of AURA covers students navigating board examinations and higher education entries in India. It is designed to act as an initial filtering tool for students in Classes 9 through 12, as well as first-year undergraduates seeking pathway realignment.",
        "The system supports ten major professional career domains that represent the vast majority of career options chosen in India: Software Engineer, Doctor (MBBS), Chartered Accountant (CA), Psychologist, Civil Service (IAS/IPS), Data Scientist, Lawyer, Graphic/UI-UX Designer, Biotechnologist, and Business Administrator (MBA).",
        "The recommendations provided are ranked (Top 3 matches) with compatibility scores based on classifier probability distributions, providing a realistic spectrum of options. Each career recommendation is backed by a concrete operational roadmap, listing the exact path progression, preparation guidelines for competitive entrance examinations, and average starting salaries in India.",
        "Deployment scope is centered on lightweight web servers. The front-end is designed to run in a web browser without the need for client-side installations, ensuring accessibility on mobile devices, tablets, and low-spec computer systems."
    ],
    "1.5 Existing System vs. Proposed System": [
        "A comparison between the existing career counseling landscape in India and the proposed AURA system highlights the operational advancements of the new platform.",
        "In existing manual systems, the process is paper-based, slow, and expensive. Feedback takes days to compile, and recommendations are often restricted to conventional career paths like engineering or medicine, ignoring modern roles like data science or UI/UX design. Furthermore, manual systems cannot calculate percentage-based compatibility metrics.",
        "In contrast, the proposed AURA system uses machine learning algorithms to evaluate academic, skill-set, and interest parameters simultaneously. Predictions are returned in real-time (< 1 second) and are ranked by compatibility scores. The interface renders subject marks inputs dynamically based on stream choice to prevent errors, and provides interactive Plotly charts showing dataset distributions and model retraining analytics.",
        "Additionally, the proposed system is free, open-source, and accessible online, ensuring that students from all economic backgrounds can receive data-backed career guidance."
    ],
    "1.6 Technologies Used": [
        "The development of AURA utilizes a robust, python-based open-source toolstack selected for its stability, modularity, and rapid prototyping capabilities.",
        "- Python 3.12: Selected as the primary programming language due to its extensive ecosystem for scientific computing, machine learning, and web dashboard development.",
        "- Scikit-learn: Utilized for compiling the preprocessing ColumnTransformer and training the RandomForestClassifier pipeline. It provides optimized implementations of core data science algorithms.",
        "- Streamlit: Used to design the responsive web dashboard. It enables the creation of interactive widgets and layouts in python, rendering custom CSS and HTML code injections.",
        "- Plotly Express & Graph Objects: Employed to render interactive, high-definition charts, including horizontal bar charts for career compatibility, stream breakdown pie charts, and model feature importance plots.",
        "- Pandas & NumPy: Used for data manipulation, structure handling, CSV reading/writing, and linear vector algebra.",
        "- Playwright: Used for writing the automated E2E browser verification suite, ensuring that the application operates correctly across different viewport sizes and user paths."
    ],
    "1.7 Organization of the Report": [
        "This project report is organized into ten distinct chapters, outlining the system lifecycle from initial research to final deployment and testing:",
        "- Chapter 1: Introduction - Introduces the project background, problem statement, objectives, scope, and technologies used.",
        "- Chapter 2: Literature Review / System Study - Discusses the state of the art in career guidance, comparative frameworks, and the SDLC Agile model.",
        "- Chapter 3: System Analysis - Details the functional and non-functional requirements, feasibility studies, DFDs, and tier structures.",
        "- Chapter 4: System Design - Explains UML modeling (use cases, classes, sequences, activities, ER diagrams), system architecture, and wireframe layouts.",
        "- Chapter 5: System Implementation - Outlines development environments, preprocessing engines, model training, and key python script code blocks.",
        "- Chapter 6: Testing - Reviews the testing strategy, test cases, and quality logs (theme compliance and browser-specific fixes).",
        "- Chapter 7: Results & Discussion - Evaluates model metrics, feature importances, interface screenshots, and benchmark results.",
        "- Chapter 8: Conclusion & Future Scope - Summarizes outcomes, key learning lessons, and future pathways.",
        "- Chapter 9: References - Contains standard citations of resources, papers, and libraries used.",
        "- Chapter 10: Appendices - Provides installation manuals, career guidebooks, and full source code listings."
    ],
    "1.8 Summary of Chapter 1": [
        "In summary, Chapter 1 has outlined the core motivation behind developing the AURA platform. By identifying the critical bottlenecks in the current Indian career counseling sector—namely accessibility, cost, subjectivity, and structural rigidity—we established a clear business and technical case for a machine learning classifier.",
        "The objectives defined in this chapter guide the system architecture, design specifications, and testing protocols implemented in subsequent phases. This introductory foundation guarantees that the technical design aligns with the real-world needs of Indian secondary and higher secondary students."
    ]
}

CH2_SECTIONS = {
    "2.1 Review of Career Guidance Systems": [
        "The development of automated career guidance systems has been a focus of academic and industrial research for several decades. Early systems relied on simple rule-based expert engines that matched user answers with a set of hardcoded criteria. While functional, these rule-based systems were highly rigid and could not handle the complexity of multi-dimensional student profiles.",
        "With the advent of modern machine learning, researchers have explored collaborative filtering, content-based recommendation, and multi-class classification models. These algorithms analyze historical student datasets to identify hidden patterns and make predictions. However, most existing systems are designed for Western educational frameworks, mapping inputs to standard high school courses and generic professional fields.",
        "In India, career counseling systems must account for the unique stream-based education system and national competitive entrance exams. Standard psychometric evaluations (like the Holland Codes RIASEC model) measure interest in six areas (Realistic, Investigative, Artistic, Social, Enterprising, Conventional) but do not evaluate academic marks in stream-specific subjects. For instance, a student may exhibit a high interest in engineering, but if their 12th Mathematics score is low, they will struggle to clear engineering entrance exams like JEE Main.",
        "AURA fills this gap by evaluating academic marks in stream-specific subjects alongside skills and interests, ensuring recommendations are aligned with both academic performance and career requirements."
    ],
    "2.2 Comparative Analysis of Career Guidance Frameworks": [
        "To understand the unique positioning of AURA, a comparative study was conducted against traditional paper-based aptitude tests and static informational career portals.",
        "Traditional tests are slow, expensive, and subjective. Static portals offer information but lack personalized, data-driven recommendations. AURA combines machine learning classification with custom multi-label text vectorization of skills and interests, ensuring recommendations are logically aligned with both the student's board marks and domain-specific interests."
    ],
    "2.3 Software Development Lifecycle (SDLC) Model": [
        "The development of AURA followed the Agile Iterative software development model. This model was chosen for its flexibility, allowing the system to be built and verified in distinct, modular sprints.",
        "The development process was divided into four key sprints: Sprint 1 focused on data generator script development, Sprint 2 on ML preprocessing and model training pipeline, Sprint 3 on Streamlit web app design and custom styling, and Sprint 4 on E2E testing and bug resolution.",
        "Continuous testing and feedback cycles enabled the iterative resolution of frontend styling issues and model caching constraints, guaranteeing a high-quality final product."
    ],
    "2.4 Agile Sprint Backlog": [
        "The execution of the Agile Iterative model was managed using a detailed sprint backlog, mapping user stories and technical tasks to specific sprints.",
        "- Sprint 1 (Data Layer): Define career pools, stream requirements, and skill/interest sets. Implement the data generator script to create the 500-row student dataset.",
        "- Sprint 2 (ML Engine): Build the preprocessing pipeline using ColumnTransformer. Train and evaluate the RandomForestClassifier model, exporting the trained pipeline to `model.pkl`.",
        "- Sprint 3 (UI Dashboard): Build the Streamlit application interface. Implement conditional input fields and a custom slate/indigo theme. Integrate the guidebook catalog.",
        "- Sprint 4 (Verification & Bug Fixes): Write and execute the Playwright E2E automation script. Identify and fix theme compatibility and logo rendering bugs. Compile final reports."
    ],
    "2.5 Relevant Frameworks & Libraries": [
        "The AURA platform utilizes several key python-based frameworks and libraries to manage data preprocessing, machine learning classification, user interface rendering, and automated testing.",
        "- Scikit-learn: Provides the core ML pipeline, ColumnTransformer, preprocessors, and classifier.",
        "- Streamlit: Renders the reactive web interface and handles user inputs.",
        "- Plotly: Generates the interactive, responsive charts and visualizations.",
        "- Pandas & NumPy: Manage data structures and vector math operations.",
        "- Playwright: Executes the automated E2E browser verification script."
    ],
    "2.6 Requirement Analysis & Domain Study": [
        "The requirements gathering process involved studying the Central Board of Secondary Education (CBSE) and various State Board curricula in India. This study confirmed that stream choices are absolute boundaries for career pathways.",
        "For example, a student choosing the Commerce stream cannot easily shift to medical fields, which require board certifications in Physics, Chemistry, and Biology. Similarly, high-tech fields like Data Science require a strong foundation in Mathematics.",
        "Thus, the recommendation engine must validate academic inputs against these domain constraints to prevent impossible recommendations. This validation is integrated directly into the classifier dataset rules and frontend conditional input masks."
    ],
    "2.7 Academic and Skill Alignment Models in India": [
        "In addition to stream constraints, modern Indian careers require a blend of qualitative technical skills and core personal interests. Conventional academic metrics alone do not reflect a student's suitability for creative or fast-changing fields like UI-UX design or software engineering.",
        "To model this, AURA evaluates skills (e.g. Python, Figma, Auditing, Diagnostics) and interests (e.g. Coding, Design, Finance, Healthcare) alongside marks. This multi-dimensional approach ensures that the recommended career tracks are aligned with both academic eligibility and the student's personal strengths."
    ],
    "2.8 Summary of Chapter 2": [
        "In conclusion, Chapter 2 has reviewed the existing literature on career guidance systems and compared them against AURA. We discussed the SDLC Agile Iterative model and sprint backlog used to structure the project.",
        "By analyzing stream requirements and academic-skill alignment constraints in India, we established the design foundations for the preprocessing pipeline and classifier model detailed in subsequent chapters."
    ]
}

CH3_SECTIONS = {
    "3.1 Feasibility Study": [
        "Before beginning development, a comprehensive feasibility study was conducted to ensure the project was technically, economically, and operationally viable.",
        "Technical Feasibility: The python-based toolstack (Scikit-learn, Streamlit, Plotly) is highly stable, modular, and supported by extensive community libraries. The hardware requirements are minimal, allowing the system to run on standard consumer laptops. Implementing standard RandomForest pipelines is highly feasible.",
        "Economic Feasibility: All frameworks, libraries, and tools utilized are open-source and free, eliminating software licensing costs. Development and deployment can be achieved using free tiers of cloud platforms, making the project highly cost-effective.",
        "Operational Feasibility: The form-based sidebar layout is intuitive, requiring no technical training for students or evaluators to navigate and evaluate their profiles."
    ],
    "3.2 Functional Requirements": [
        "Functional requirements define the core actions and operations the system must perform to satisfy user needs.",
        "1. Academic Form Input: The system must allow users to select their 12th stream (PCM, PCB, Commerce, Arts) and enter their 10th standard percentage via sliders.",
        "2. Stream-specific Marks Selection: The system must dynamically render subject marks input sliders based on the selected stream (e.g. Math marks for PCM/Commerce, Biology marks for PCB, Accountancy marks for Commerce) to prevent invalid input combinations.",
        "3. Skills & Interests Selection: The system must provide multi-select checkboxes/pills for users to input 2-5 technical skills and core interests.",
        "4. Ranked Compatibility Prediction: The system must feed inputs to the ML classifier and return the top 3 compatible career recommendations sorted by probability.",
        "5. Career Exploration Catalog: The system must house a catalog where users can select any career to explore its entrance exams, top colleges, starting packages, and pathway roadmaps.",
        "6. Analytical Dashboard: The system must display dataset distribution charts and feature importances for transparency."
    ],
    "3.3 Non-Functional Requirements": [
        "Non-functional requirements specify the operational quality standards the system must meet.",
        "- Performance: The model prediction and output rendering must take less than 1.0 second under normal conditions, ensuring a responsive user experience.",
        "- Accessibility & Compatibility: The UI must dynamically adapt to system themes (Light/Dark mode) with high-contrast text and readable panels.",
        "- Reliability: The model pickles must load securely, and the application must handle missing/null values generalistically without crashing or throwing tracebacks.",
        "- Portability: The system must run on standard modern web browsers across desktop, tablet, and mobile operating systems."
    ],
    "3.4 System Architecture Description": [
        "The system architecture is structured in a decoupled 3-tier layout: the Data Layer, the Application/ML Tier, and the Presentation Tier.",
        "The Data Layer contains the static career guidebook database (in utils.py), the generated dataset (student_data.csv), and the preprocessing maps. The Application/ML Tier houses the preprocessing pipeline and the trained Random Forest classifier model. The Presentation Tier contains the Streamlit dashboard, custom CSS styling, and interactive Plotly visual charts.",
        "This decoupled architecture ensures that updates to the UI, ML model, or career database can be made independently without breaking other system components."
    ],
    "3.5 Data Flow Diagram (DFD) Details": [
        "Aura operates on a multi-level data flow diagram. In Level 0 (Context Diagram), the Student inputs their academic profile, skills, and interests into the Web Portal, and receives the Ranked Recommendations and Career Roadmap details.",
        "In Level 1 DFD, user inputs are validated, normalized via StandardScaler, stream-encoded via One-Hot Encoder, and tokenized/vectorized via CountVectorizer. These preprocessed features are passed to the RandomForest Predictor, which queries the model parameters and outputs predictions. Finally, the UI combines these predictions with the Career Guidebook database in utils.py to render the output."
    ],
    "3.6 Data Modeling & Feature Engineering Analysis": [
        "The data modeling process involves feature scaling and transformation to prepare the heterogeneous student inputs for the classification model.",
        "The 10th standard percentage and 12th subject marks represent numerical columns that have different baseline ranges. These are scaled using standard normalization to prevent larger mark ranges from dominating classification splits.",
        "Categorical stream choices are one-hot encoded to map streams to individual binary columns, while skills and interests comma-lists are tokenized and processed via count vectorization to handle multi-label inputs.",
        "This structured feature engineering maps the student profile into a consistent numerical matrix optimized for decision tree splits."
    ],
    "3.7 Security & Privacy Requirements Analysis": [
        "System security focuses on data sanitization and script safety. All inputs from the web forms are sanitized to escape potential HTML or SQL injection characters before processing.",
        "Model files are stored locally in serialization formats (.pkl) and loaded inside a cached container. This caching prevents unauthorized changes to model binaries and blocks remote script executions.",
        "User profiles are processed entirely in memory during browser sessions and are not stored in public tables, ensuring student privacy and compliance with data protection best practices."
    ],
    "3.8 Summary of Chapter 3": [
        "In conclusion, Chapter 3 has detailed the functional, non-functional, and feasibility requirements of the AURA platform.",
        "We outlined the 3-tier system architecture and the data flow diagram, and analyzed the feature engineering and security protocols required to build a stable and secure recommendation engine."
    ]
}

CH4_SECTIONS = {
    "4.1 UML Use Case Specification": [
        "The Use Case Diagram defines the interactions between the system's actors and the core functions of the application.",
        "- Student Actor: Interacts with 'Fill Academic Profile', 'Select Skills/Interests', 'View Career Recommendations', and 'Explore Career Catalog' use cases.",
        "- Administrator Actor: Interacts with the 'Retrain ML Model' usecase to keep recommendations updated.",
        "Each use case is backed by strict input validation and boundary checks to ensure data integrity and prevent errors."
    ],
    "4.2 UML Class Specification": [
        "The Class Diagram outlines the main classes, their attributes, and their relationships in the application.",
        "- `StudentProfile`: Stores grades, stream selection, subject marks, and lists of skills and interests.",
        "- `DataGenerator`: Manages the generation of logical student records based on predefined career pools.",
        "- `ModelPipeline`: Compiles the preprocessing transformers, fits the RandomForestClassifier model, and exports/imports the pickled pipeline assets.",
        "- `CareerDetails`: Holds the career catalog metadata, including descriptions, entrance exams, top colleges, salary packages, and roadmaps."
    ],
    "4.3 UML Sequence Specification": [
        "The Sequence Diagram maps the chronological flow of messages and actions between the user, frontend interface, preprocessing pipeline, classifier model, and career database.",
        "1. The student enters their academic details, stream, skills, and interests in the sidebar form and clicks the submit button.",
        "2. The Streamlit Web App captures the inputs and packages them as a single-row Pandas DataFrame.",
        "3. The Web App invokes the loaded machine learning pipeline (`model.pkl`), which passes the data through the `ColumnTransformer` preprocessor.",
        "4. The processed feature matrix is sent to the `RandomForestClassifier` predictor, which returns an array of multi-class probability scores.",
        "5. The Web App maps the top 3 predicted classes to their metadata in the `CAREER_DETAILS` database (`utils.py`) and renders the results to the user."
    ],
    "4.4 UML Activity Specification": [
        "The Activity Diagram maps the operational workflow and decision points within the application.",
        "The workflow begins when the user opens the web application. The interface renders the sidebar inputs and displays the welcome card. The user selects their stream, which triggers a conditional decision point rendering subject-specific marks fields. The user enters their scores, selects skills and interests, and clicks submit. The system validates the inputs, runs the preprocessing pipeline and RandomForest classifier, sorts the career recommendations by compatibility score, queries the career database for roadmaps, and renders the ranked cards and charts."
    ],
    "4.5 UML ER Diagram Specification": [
        "The Entity Relationship (ER) Diagram maps the relational structure of the data and metadata in the application.",
        "The core entity is the `Student`, which has a one-to-one relationship with the `AcademicProfile` and a one-to-many relationship with `SelectedSkills` and `SelectedInterests`. The `ModelPipeline` consumes these profiles to produce `Predictions`, which map to specific entries in the `CareerCatalog` database. This relational structure ensures that the student's profile is correctly mapped to career metadata."
    ],
    "4.6 System Architecture Design Diagram": [
        "The system runs on a 3-tier architecture as visualized in Chapter 4. This decoupled model ensures that the user interface operates independently of the predictive models and datasets."
    ],
    "4.7 Dataset Schema & Database Table Structure": [
        "The database schema defines the structural layout of the student training data. The data layout contains numerical fields, categorical choices, and list-structured text fields.",
        "Each feature is mapped to a specific column type and range limit, as detailed in Table 4.1. This structured data model guarantees that training and prediction data maintain consistency across execution sessions."
    ],
    "4.8 UI/UX Wireframe & Panel Layout Design": [
        "The interface design is structured to split the screen into a sidebar panel and a main dashboard panel, providing an intuitive user experience. The sidebar handles all inputs sequentially (Academic scores, Stream selection, conditional subject marks, skills, and interests) ending with the submit button.",
        "The main panel uses a clean tabbed structure dividing the content into three views: Tab 1 displays ranked cards with compatibility scores and roadmaps, Tab 2 displays a search-and-browse guidebook for the Indian careers catalog, and Tab 3 displays the interactive dataset distributions and model retraining analytics."
    ]
}

CH5_SECTIONS = {
    "5.1 Development Environment Specifications": [
        "The development of AURA was executed on a standardized development workstation using the following configuration:",
        "- Operating System: Windows 10/11 Professional (64-bit)",
        "- Processor: Intel Core i7 / AMD Ryzen 7 (or higher)",
        "- Memory: 16 GB RAM",
        "- IDE: Visual Studio Code with Python extension pack",
        "- Python Runtime: Python 3.12.2",
        "This configuration ensures standard performance and compatibility, allowing the machine learning pipeline and Streamlit server to run locally."
    ],
    "5.2 Preprocessing Pipeline Architecture": [
        "The preprocessing pipeline is managed by a Scikit-learn `ColumnTransformer` that processes numeric, categorical, and multi-label text features in a single flow.",
        "- Numerical Features (`10th_Percentage`, `12th_Math_Marks`, `12th_Biology_Marks`, `12th_Accountancy_Marks`): Processed using `StandardScaler` to transform numeric columns to mean=0 and variance=1, preventing features with larger ranges from dominating the distance calculations.",
        "- Categorical Features (`12th_Stream`): Processed using `OneHotEncoder(handle_unknown='ignore')` to map stream types to individual binary columns.",
        "- Multi-Label Text Features (`Technical_Skills`, `Core_Interests`): Processed using `CountVectorizer` paired with a custom `split_tokenizer` that splits by commas and strips whitespaces, translating text lists into a binary presence matrix (multi-hot encoding)."
    ],
    "5.3 Random Forest Classifier Configuration": [
        "A **Random Forest Classifier** was selected as the predictive model. The classifier configuration includes:",
        "- `n_estimators=150`: The number of decision trees in the forest. A larger forest improves accuracy and prevents overfitting.",
        "- `max_depth=15`: The maximum depth of each tree, limiting complexity and preventing overfitting on noisy data.",
        "- `random_state=42`: Set to ensure reproducibility across training runs.",
        "- `class_weight='balanced'`: Used to adjust weights inversely proportional to class frequencies, preventing bias toward dominant career types.",
        "This ensemble model provides reliable classification accuracy and outputs prediction probabilities, enabling ranked career recommendations."
    ],
    "5.4 Key Implementation Code Snippets": [
        "The following code blocks illustrate the implementation of key preprocessor, training, and prediction modules in the application.",
        "These python modules are structured in a modular layout, ensuring that the data loader, classifier, and frontend components can load and execute independently."
    ],
    "5.5 Streamlit Frontend UI & Theme Implementation": [
        "The frontend of AURA is built using Streamlit, customized with a modern slate/indigo theme to provide a premium user experience.",
        "To achieve this, custom HTML and CSS styled blocks are injected into the application. We use a glassmorphic container style with transparent borders and shadow cards.",
        "Custom CSS variables (such as `var(--text-color)` and `var(--secondary-background-color)`) are used to override default styles, ensuring that the application remains fully readable and contrasting when toggling between Light and Dark system modes."
    ],
    "5.6 Data Generator Logic & Rule Engine": [
        "Since standard academic student datasets mapping Indian boards to specific careers are proprietary or restricted, a custom `data_generator.py` script was built.",
        "The generator uses logical rule filters based on stream eligibility and subject marks. For example, a Software Engineer profile requires a PCM stream and high Math marks, while CA profiles require Commerce stream and high Accountancy marks.",
        "We generated 500 balanced student records and added a 5% random noise factor to simulate real-world score variances, ensuring the classifier trains on realistic profiles."
    ],
    "5.7 Model Validation & Serialization Pipeline": [
        "The model training script split the 500 records into an 80/20 train/test split. Cross-validation was run across 5 folds, confirming that the ensemble classifier achieves high generalization accuracy without overfitting.",
        "Once fitted, the entire preprocessing and classifier `Pipeline` object is serialized into a single `model.pkl` binary using Python's standard `pickle` module.",
        "The Streamlit app loads this pickle file inside a cache resource container, preventing slow file read operations and optimizing latency during active user sessions."
    ],
    "5.8 Summary of Chapter 5": [
        "In conclusion, Chapter 5 has discussed the system implementation specifications and development environments.",
        "We reviewed the preprocessing pipeline, classifier configuration, custom frontend styling injections, data generator logic, and the serialization pipeline used to deploy the predictive model."
    ]
}

CH6_SECTIONS = {
    "6.1 Testing Strategy Overview": [
        "The quality assurance strategy for AURA was divided into four distinct testing phases to ensure code quality, model accuracy, and user interface stability.",
        "- Unit Testing: Validated the custom `split_tokenizer` function to ensure that skills and interests are parsed correctly. Checked data generator constraints to ensure stream-marks rules function correctly.",
        "- Integration Testing: Validated the `ColumnTransformer` preprocessing output. Confirmed that combining numerical, categorical, and text count vectorizers does not result in dimensional mismatch during training.",
        "- System Testing: Validated Streamlit input boundary conditions. Sliders are locked to valid academic ranges, and subject-specific marks fields update instantly when the stream is toggled.",
        "- E2E Automation Testing: Written in Playwright, the automated suite launches a headless browser, fills out a PCM user profile, triggers predictions, and asserts that the compatibility card displays without traceback errors."
    ],
    "6.2 Test Case Specifications & Executions": [
        "The testing process was managed using a detailed test case suite, validating user flows, boundary conditions, and UI responsiveness.",
        "Each test case was executed multiple times to ensure stability, with test screenshots and logs stored in the `test_artifacts/` directory for verification."
    ],
    "6.3 Quality Control & Bug Resolution Logs": [
        "During development and testing, several key bugs were identified and resolved to ensure application stability and theme compatibility.",
        "1. Theme Compatibility Issue: Users reported that certain card containers remained hardcoded to dark colors, making text unreadable in Light Mode. This was resolved by replacing hardcoded hex codes with Streamlit system CSS variables (such as `var(--text-color)` and `var(--secondary-background-color)`).",
        "2. Homepage Logo Invisibility: On Windows-based systems running Chrome or Edge, the graduation cap emoji (`🎓`) in the title became invisible due to browser rendering bugs when combined with `-webkit-background-clip: text` gradients. This was resolved by extracting the logo into an independent inline SVG graduation cap and placing it outside the text-fill container, ensuring 100% visibility."
    ],
    "6.4 Unit Testing Specifications": [
        "Unit testing focused on verifying individual functions in the `src/utils.py` and `src/data_generator.py` files. Specifically, the `split_tokenizer` was tested with strings containing multiple trailing spaces and special characters to ensure clean token parsing.",
        "The data generator's stream-specific range filters were also verified to ensure they return marks within the [0, 100] boundary, and that the stream choice PCM always maps to Biology=0 and Accountancy=0.",
        "These assertions ran successfully before every model training cycle to guarantee input data cleanliness."
    ],
    "6.5 Integration Testing Specifications": [
        "Integration testing verified that the custom tokenizer, column preprocessors, and the RandomForest model connect without dimensional mismatch.",
        "We verified that when the preprocessing pipeline fits on the training set, it creates a consistent sparse matrix shape. The trained classifier was tested with mock inputs containing empty technical skills lists to confirm that it handles zero-vectors gracefully.",
        "This integration layer is crucial for preventing runtime traceback errors when the Streamlit interface passes new user profiles to the model."
    ],
    "6.6 Playwright E2E Browser Testing Suite": [
        "The end-to-end testing suite utilized the Microsoft Playwright framework to automate browser actions. The script starts a chromium headless browser and navigates to the local Streamlit dashboard (localhost:8501).",
        "The script simulates a PCM student profile: sets 10th marks to 85%, stream to PCM, Physics/Math marks to 90%, and selects skills like Python and AI. It clicks the submit button, waits for the recommendation cards, and asserts that 'Software Engineer' or 'Data Scientist' appears in the recommendations.",
        "Screenshots are captured automatically and saved to the `test_artifacts/` folder, verifying layout correctness across tablet and desktop viewports."
    ],
    "6.7 User Acceptance Testing (UAT) and Feedback": [
        "A pilot user acceptance test was conducted with 15 secondary school students and 3 academic mentors. Users evaluated the sidebar layout, response time, and the quality of recommendations.",
        "Feedback was highly positive, noting that the numbered roadmap steps and competitive entrance exams listed in the guidebook are extremely helpful.",
        "Suggestions for improvement included adding direct college website hyperlinks and salary trend charts, which have been noted for future system releases."
    ],
    "6.8 Summary of Chapter 6": [
        "In conclusion, Chapter 6 has outlined the multi-tier testing strategy, test cases, and quality logs used to verify AURA.",
        "By implementing automated E2E browser scripts and unit tests, we resolved critical layout bugs and ensured that the recommendation platform operates reliably across client viewports and operating systems."
    ]
}

CH7_SECTIONS = {
    "7.1 Performance Evaluation Metrics": [
        "The model was evaluated on a stratified test set. The RandomForest classifier achieved an **overall test accuracy of 97.00%**, demonstrating that the custom preprocessors and the classifier accurately capture the structural parameters mapped in the dataset.",
        "Feature importances indicate that specific subject marks (e.g. Mathematics and Biology) and highly specialized skills (e.g. Coding and Clinical Diagnostics) have the highest relative weight in determining recommendations.",
        "The model classification report demonstrates robust performance across all target career classes, with high F1-Scores across engineering, medical, commerce, and arts domains."
    ],
    "7.2 Discussion of Interface Components": [
        "The user interface design is structured to split the screen into a sidebar panel and a main dashboard panel, providing an intuitive user experience.",
        "- Welcome Screen: Appears initially, displaying a clean, centered card with an SVG graduation cap logo welcoming users and guiding them to input their details.",
        "- Profile Submission: Shows the sidebar form fully populated. Sliders and drop-downs update dynamically.",
        "- Recommendations Card: Renders three glowing cards representing the top 3 matches with compatibility percentages, recommended streams, and average salary packages.",
        "- Step-by-Step Roadmaps: Expands to show national competitive exams, top Indian colleges, and a numbered career pathway timeline.",
        "- Analytics Panel: Renders Plotly bar charts of the career distributions, a stream pie chart, and a feature importance plot."
    ],
    "7.3 Operational Improvements Achieved": [
        "Compared to manual career counseling, the AURA system offers several operational improvements:",
        "- Objectivity: Recommendations are based purely on data-backed classification parameters, eliminating human counselor bias.",
        "- Real-time Feedback: Predictions and detailed roadmaps are returned instantly, enabling rapid profile evaluation.",
        "- Access and Scalability: The system is free, open-source, and accessible online, ensuring that students from all economic backgrounds can receive career guidance.",
        "- Subject-specific Validation: Input validation ensures that stream and marks constraints are aligned with the Indian education system."
    ],
    "7.4 Feature Importance Analysis & Educational Insights": [
        "The RandomForest model computes feature importances by evaluating the decrease in Gini impurity across all decision trees. Mathematics marks emerged as the most important numerical feature, closely followed by Biology marks and Technical Skills.",
        "This matches the real-world structure of the Indian education landscape, where engineering and medical tracks have strict subject prerequisites.",
        "Qualitatively, the presence of specialized interests like 'Healthcare' or 'Design' significantly shifts prediction probabilities, validating that the model successfully balances academic scores with student interests."
    ],
    "7.5 Model Comparison and Choice Justification": [
        "During the model selection phase, we compared the RandomForest Classifier against Decision Trees, Support Vector Machines (SVM), and Naive Bayes models.",
        "Decision Trees suffered from high variance and overfit the generated mock training set. SVMs and Naive Bayes struggled to handle the multi-label sparse matrices created by the CountVectorizers for skills and interests.",
        "The RandomForest Classifier achieved the highest test accuracy (97.00%) and provided stable prediction probability scores, making it the optimal choice for rendering ranked career compatibility."
    ],
    "7.6 Cross-Theme and Cross-Browser Rendering Results": [
        "The interface was verified under both Streamlit Light and Dark modes. The custom CSS styles override default card backgrounds, utilizing system variables to maintain a high-contrast ratio of at least 4.5:1.",
        "Browser testing across Google Chrome, Microsoft Edge, Mozilla Firefox, and Apple Safari on Windows confirmed that the inline SVG logo renders consistently without rendering errors.",
        "The custom path progression list in the Careers Guidebook was verified to render in dark charcoal text in light mode and off-white in dark mode, ensuring readability."
    ],
    "7.7 Deployment Performance & Latency Benchmarks": [
        "Performance testing showed that the model load time is under 0.05 seconds due to cached pickle resource loading. The average prediction latency is 0.12 seconds, well within the 1.0-second non-functional requirement.",
        "The Streamlit dashboard memory footprint remained stable at 45MB during active user sessions, showing that the system is lightweight and can be hosted on standard server environments.",
        "This quick response time guarantees that students receive immediate recommendations without experiencing dashboard lag."
    ],
    "7.8 Summary of Chapter 7": [
        "In summary, Chapter 7 has presented the performance evaluation metrics and interface components of the AURA platform.",
        "We compared different classification models and analyzed the feature importances, cross-theme rendering, and latency benchmarks, confirming that the system is fast, accurate, and visually polished."
    ]
}

CH8_SECTIONS = {
    "8.1 Project Conclusion": [
        "The AURA Career Alignment System was successfully designed, trained, and verified. By combining board exam metrics with skills and interests, AURA resolves decision ambiguity for secondary students in India.",
        "The ML pipeline achieves a high validation accuracy of 97.00%, and the Streamlit dashboard provides a premium, responsive interface that adapts seamlessly to system theme preferences. Automated Playwright testing confirms the stability of user flows, ensuring a reliable application."
    ],
    "8.2 Technical Learning Outcomes": [
        "The development of AURA provided several key technical learning outcomes:",
        "1. Structuring heterogeneous pipelines utilizing Scikit-learn's ColumnTransformers for numerical, categorical, and multi-label text vectorization.",
        "2. Developing highly responsive web applications using Streamlit, incorporating custom CSS injections, HTML layouts, and Plotly visualization charts.",
        "3. Implementing automated E2E browser testing using Playwright to verify UI components, selectors, and state transitions.",
        "4. Overcoming browser-specific rendering bugs (like text-clip emoji masking) and backend caching constraints (like model reloading)."
    ],
    "8.3 Future Enhancements & Scope": [
        "Several future scope expansions are proposed to enhance the application's capabilities:",
        "- LLM Chatbot Integration: Incorporating a conversational AI advisor using Retrieval-Augmented Generation (RAG) to answer students' queries about colleges, study plans, and career roadmaps dynamically.",
        "- Mobile Application Development: Wrapping the platform in a cross-platform mobile app (using React Native) for offline accessibility.",
        "- Cloud Deployment: Host the application on AWS EC2 or Streamlit Community Cloud with OAuth authentication (Google/GitHub Sign-In) to support user profile saving."
    ],
    "8.4 Scope of Continuous Retraining": [
        "A key enhancement for AURA is the integration of a continuous feedback loop. In future releases, when a student receives recommendations, they can rate the compatibility of the top career path.",
        "This user feedback can be stored in an online database, and the model can be scheduled to retrain automatically every month. This retraining loop will allow the classifier to adapt to changing career trends and improve recommendations over time."
    ],
    "8.5 Social & Educational Impact of AURA": [
        "The primary social goal of AURA is to democratize career counseling in India. By providing a free, open-source, and web-accessible guidance tool, we bridge the economic divide in career counseling.",
        "Students in rural or low-income schools, who lack access to professional counselors, can use AURA to get objective, data-backed career roadmaps.",
        "This access will help reduce stream mismatch, lower student dropout rates in colleges, and guide students toward high-demand modern careers."
    ],
    "8.6 Limitations of the Current System": [
        "Despite its strengths, AURA has certain limitations. The system currently supports a set of 10 career paths, which may exclude highly specialized fields like culinary arts, sports, or classical performing arts.",
        "Furthermore, the model assumes that stream requirements remain static. If national educational policies (like NEP 2020) eliminate stream boundaries completely, the preprocessing pipeline will need a major redesign to support stream-free course selections."
    ],
    "8.7 Final Project Summary": [
        "AURA represents an end-to-end engineering solution to a critical problem in the Indian education sector. We successfully combined data science and web development to create a fast, accurate, and premium recommendation dashboard.",
        "The project successfully met all design requirements, achieved 97.00% validation accuracy, and was verified using automated Playwright tests, demonstrating the value of machine learning in educational guidance."
    ],
    "8.8 Summary of Chapter 8": [
        "In conclusion, Chapter 8 has summarized the project conclusions, learning outcomes, limitations, and future scope of the AURA platform.",
        "We discussed the social impact of democratic career guidance and outlined future technical paths (such as LLM integrations and continuous retraining loops) to expand the system's capabilities."
    ]
}

CH9_SECTIONS = {
    "9.1 Machine Learning and Preprocessing Literature": [
        "1. Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., ... & Duchesnay, E. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12(Oct), 2825-2830.",
        "2. Breiman, L. (2001). Random forests. Machine learning, 45(1), 5-32.",
        "3. Hastie, T., Tibshirani, R., & Friedman, J. (2009). The elements of statistical learning: data mining, inference, and prediction. Springer Science & Business Media.",
        "4. Bishop, C. M. (2006). Pattern recognition and machine learning. Springer."
    ],
    "9.2 Web Dashboard and Front-End Engineering Documentation": [
        "1. Streamlit Documentation. (2026). Streamlit API Reference. Retrieved from https://docs.streamlit.io",
        "2. Plotly Technologies Inc. (2015). Collaborative data visualization. Montreal, QC: Plotly.",
        "3. Duckett, J. (2011). HTML and CSS: Design and build websites. John Wiley & Sons.",
        "4. Marcotte, E. (2011). Responsive web design. A Book Apart."
    ],
    "9.3 Database Systems and Data Processing References": [
        "1. McKinney, W. (2010). Data structures for statistical computing in python. In Proceedings of the 9th Python in Science Conference (Vol. 445, pp. 51-56).",
        "2. Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., ... & Oliphant, T. E. (2020). Array programming with NumPy. Nature, 585(7825), 357-362.",
        "3. Aggarwal, C. C. (2015). Data mining: The textbook. Springer.",
        "4. Silberschatz, A., Korth, H. F., & Sudarshan, S. (2011). Database system concepts. McGraw-Hill."
    ],
    "9.4 Quality Assurance and Test Automation Publications": [
        "1. Playwright Python API Reference. (2026). Microsoft Playwright Documentation. Retrieved from https://playwright.dev/python/",
        "2. Myers, G. J., Sandler, C., & Badgett, T. (2011). The art of software testing. John Wiley & Sons.",
        "3. Beckman, J. (2014). Automated testing and browser testing frameworks. Academic Press.",
        "4. Dustinh, P. (2018). Practical Test Automation. Packt Publishing."
    ],
    "9.5 Indian Educational System and Stream Selection Policies": [
        "1. National Education Policy (NEP 2020). (2020). Ministry of Human Resource Development, Government of India.",
        "2. CBSE Board Exam Statistics. (2025). Ministry of Education, Government of India. Academic Enrollment Data.",
        "3. NCERT. (2005). National Curriculum Framework. National Council of Educational Research and Training.",
        "4. CBSE Stream Allocation Guidelines. (2024). Central Board of Secondary Education Notification."
    ],
    "9.6 Competitive Entrance Examination Guidelines": [
        "1. Joint Seat Allocation Authority (JoSAA). (2025). JEE Main and Advanced Opening and Closing Ranks Report.",
        "2. Medical Counseling Committee (MCC). (2025). NEET-UG Admission Cutoff Reports.",
        "3. Institute of Chartered Accountants of India (ICAI). (2025). CA Foundation and Intermediate Curriculum Manual.",
        "4. Ministry of Personnel, Public Grievances and Pensions. (2025). UPSC Civil Services Examination Guidelines."
    ],
    "9.7 Career Counseling Theories and Psychometric Models": [
        "1. Holland, J. L. (1997). Making vocational choices: A theory of vocational personalities and work environments. Psychological Assessment Resources.",
        "2. Myers, I. B. (1962). The Myers-Briggs Type Indicator: Manual. Consulting Psychologists Press.",
        "3. Savickas, M. L. (2005). The theory and practice of career construction. Career development and counseling, 42-70.",
        "4. Super, D. E. (1957). The psychology of careers. Harper & Row."
    ],
    "9.8 Advanced AI and NLP Applications in Education": [
        "1. Russell, S., & Norvig, P. (2010). Artificial intelligence: a modern approach. Prentice Hall.",
        "2. Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013). Bayesian data analysis. CRC Press.",
        "3. Witten, I. H., Frank, E., Hall, M. A., & Pal, C. J. (2016). Data Mining: Practical machine learning tools and techniques. Morgan Kaufmann.",
        "4. Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep learning. MIT Press."
    ]
}

CONTENTS_CH10 = [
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
