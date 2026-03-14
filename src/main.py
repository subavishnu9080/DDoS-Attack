import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import classification_report
import joblib

# Load dataset (assuming CSV format)
def load_data(file_path):
    # For CICIDS2017, you might need to handle multiple files or specific preprocessing
    if 'cicids' in file_path.lower():
        # CICIDS2017 has multiple CSV files, you might need to combine them
        # For simplicity, assuming a single file or preprocessed version
        df = pd.read_csv(file_path, low_memory=False)
        # CICIDS2017 uses 'Label' column for classification
        if 'Label' in df.columns:
            df['label'] = df['Label'].apply(lambda x: 1 if 'DDoS' in str(x) else 0)
        return df
    else:
        return pd.read_csv(file_path)

# Preprocess data
def preprocess_data(df):
    # Example preprocessing: handle missing values, encode categorical variables
    df = df.dropna()
    # Drop categorical string columns that scikit-learn can't handle
    categorical_cols = ['source_ip', 'dest_ip', 'protocol']
    df = df.drop(columns=[col for col in categorical_cols if col in df.columns], errors='ignore')
    # Add more preprocessing steps as needed
    return df

# Train model
def train_model(X_train, y_train, model_type):
    if model_type == 'rf':
        model = RandomForestClassifier(n_estimators=100, random_state=42)
    elif model_type == 'svm':
        model = SVC(random_state=42)
    elif model_type == 'nn':
        model = MLPClassifier(random_state=42)
    else:
        raise ValueError(f"Unknown model type: {model_type}")
    model.fit(X_train, y_train)
    return model

# Evaluate model
def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    print(classification_report(y_test, y_pred))

# Main function
if __name__ == "__main__":
    # Example usage
    data = load_data('data/ddos_dataset.csv')  # Replace with actual dataset path
    data = preprocess_data(data)

    # Assume 'label' is the target column
    X = data.drop('label', axis=1)
    y = data['label']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train and evaluate multiple models
    models = ['rf', 'svm', 'nn']
    for model_type in models:
        print(f"\nTraining {model_type.upper()} model...")
        model = train_model(X_train, y_train, model_type)
        print(f"Evaluating {model_type.upper()} model:")
        evaluate_model(model, X_test, y_test)
        
        # Save model
        joblib.dump(model, f'models/ddos_detector_{model_type}.pkl')
