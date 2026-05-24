# Aura: AI-Driven Student Career Recommendation System
### Tailored for the Indian Secondary and Higher Secondary Education Landscape

Aura is a machine-learning-powered career guidance application. By mapping class 10th grades, class 12th streams (PCM, PCB, Commerce, Arts), subject-specific scores (Mathematics, Biology, Accountancy), and behavioral parameters (skills and interests), Aura recommends the top three matching professional career paths with compatibility scores.

---

## 📁 Project Structure

```
student-career-recommendation/
│
├── data/
│   ├── student_data.csv          # Generated mock dataset (500 rows)
│   ├── model.pkl                 # Pickled ML pipeline (Preprocessors + Random Forest)
│   └── preprocess_maps.pkl       # Pickled dictionary of unique skills, interests, and streams
│
├── src/
│   ├── __init__.py
│   ├── data_generator.py         # Script to generate logical mock data
│   ├── model.py                  # Script to preprocess features & train the Random Forest
│   └── utils.py                  # Database of careers, roadmaps, exams, and tokenizers
│
├── app.py                        # Streamlit web application (Frontend UI)
├── requirements.txt              # Project package dependencies
├── DOCUMENTATION.md              # In-depth system design & college evaluation manual
├── .gitignore                    # Git ignore file
└── README.md                     # Quickstart documentation (This file)
```

---

## ⚙️ Quickstart Installation & Setup

Follow these commands to configure the project locally:

### 1. Install Dependencies
Ensure you have Python 3.10+ installed. Install the required libraries:
```bash
pip install -r requirements.txt
```

### 2. Generate the Dataset
Create the mock student records dataset:
```bash
python src/data_generator.py
```
*This outputs `data/student_data.csv` containing 500 rows of logically-mapped profiles.*

### 3. Train the Classifier
Fit the preprocessing pipeline and the classification model:
```bash
python -m src.model
```
*This calculates and displays a training evaluation report (~97% test accuracy) and writes `data/model.pkl` and `data/preprocess_maps.pkl`.*

### 4. Boot Up the Dashboard
Start the Streamlit development server:
```bash
streamlit run app.py
```
*The portal will launch in your browser at `http://localhost:8501`.*

---

## 👩‍🎓 Test Personas for Evaluators

Input these profiles to demonstrate the accuracy of the system:

* **Tech Profile (PCM)**: Select **PCM** stream, set Math Marks to `90`+, choose skills `Python`, `Algorithms` and interests `Coding`, `Technology`. 
  * *Expected Output*: **Software Engineer** / **Data Scientist**.
* **Medical Profile (PCB)**: Select **PCB** stream, set Biology Marks to `95`+, choose skills `Clinical Diagnostics` and interests `Healthcare`, `Biology`. 
  * *Expected Output*: **Doctor (MBBS)** / **Biotechnologist**.
* **Business Profile (Commerce)**: Select **Commerce** stream, set Accountancy to `90`+, choose skills `Excel`, `Tally` and interests `Finance`, `Accounting`. 
  * *Expected Output*: **Chartered Accountant (CA)** / **Business Administrator (MBA)**.

---

## 📚 In-Depth Project Documentation

For a comprehensive review of:
- **System Architecture** (Flow diagram & design layout)
- **Feature Engineering** & **Data Preprocessing choices** (One-Hot, StandardScaler, CountVectorizer)
- **Machine Learning Selection** (Random Forest choice, hyperparameter weights, evaluation metrics)
- **Detailed Evaluation Instructions**

Please refer to the separate **[DOCUMENTATION.md](file:///C:/Users/bhave/OneDrive/Documents/student-career-recommendation/DOCUMENTATION.md)** file in the root folder.
