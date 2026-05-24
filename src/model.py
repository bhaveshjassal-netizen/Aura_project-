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
