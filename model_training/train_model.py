# model_training/train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report, accuracy_score
import pickle
import os

DATA_PATH = "SMSSpamCollection"
MODELS_DIR = "../models"  # relative to this file

def load_data(path):
    df = pd.read_csv(path, sep='\t', header=None, names=['label', 'message'])
    df['label_num'] = df['label'].map({'ham': 0, 'spam': 1})
    return df

def train_and_save():
    os.makedirs(MODELS_DIR, exist_ok=True)
    df = load_data(DATA_PATH)
    X = df['message']
    y = df['label_num']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    vectorizer = TfidfVectorizer(stop_words='english', max_df=0.95, min_df=2, ngram_range=(1,2))
    clf = MultinomialNB()

    pipeline = make_pipeline(vectorizer, clf)
    pipeline.fit(X_train, y_train)

    preds = pipeline.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"Test Accuracy: {acc:.4f}")
    print(classification_report(y_test, preds))

    # Save pipeline (contains vectorizer and model together)
    model_path = os.path.join(MODELS_DIR, "model.pkl")
    with open(model_path, "wb") as f:
        pickle.dump(pipeline, f)
    print(f"Saved model to {model_path}")

if __name__ == "__main__":
    train_and_save()
