#!/usr/bin/env python3
"""
Spam Detection CLI - Direct terminal run.
Load models from notebook, predict spam/ham interactively or from file.
Run: python spam_cli.py
"""

import sys
import joblib
import argparse
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

def load_model():
    try:
        model = joblib.load('svm_spam_model.pkl')
        vectorizer = joblib.load('tfidf_vectorizer.pkl')
        print('✅ Models loaded successfully.')
        return model, vectorizer
    except FileNotFoundError as e:
        print(f'❌ Error: {e}')
        print('Run spam_detection.ipynb first to generate .pkl files.')
        sys.exit(1)

def predict_message(model, vectorizer, message):
    input_tfidf = vectorizer.transform([message])
    prediction = model.predict(input_tfidf)[0]
    probs = model.predict_proba(input_tfidf)[0]
    confidence = max(probs) * 100
    label = '🚨 SPAM' if prediction == 1 else '✅ HAM'
    return label, confidence, probs[1]*100  # spam prob

def main():
    parser = argparse.ArgumentParser(description='Spam Detection CLI')
    parser.add_argument('--interactive', '-i', action='store_true', help='Interactive mode (default)')
    parser.add_argument('--file', '-f', help='Predict from text file')
    parser.add_argument('--message', '-m', help='Single message to predict')
    args = parser.parse_args()

    model, vectorizer = load_model()

    if args.message:
        label, conf, spam_prob = predict_message(model, vectorizer, args.message)
        print(f'\n{label}')
        print(f'Confidence: {conf:.2f}%')
        print(f'Spam probability: {spam_prob:.2f}%')
        return

    if args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                text = f.read().strip()
            label, conf, spam_prob = predict_message(model, vectorizer, text)
            print(f'\nFile: {args.file}')
            print(f'{label}')
            print(f'Confidence: {conf:.2f}%')
            print(f'Spam probability: {spam_prob:.2f}%')
        except Exception as e:
            print(f'Error reading file: {e}')
        return

    # Interactive mode (default)
    print('\n🔍 Spam Detector CLI (Ctrl+C to exit)')
    print('Enter messages (empty line to quit):\n')
    while True:
        try:
            message = input('Message: ').strip()
            if not message:
                print('👋 Goodbye!')
                break
            label, conf, spam_prob = predict_message(model, vectorizer, message)
            print(f'{label} | Confidence: {conf:.2f}% | Spam prob: {spam_prob:.2f}%\n')
        except KeyboardInterrupt:
            print('\n👋 Goodbye!')
            break

if __name__ == '__main__':
    main()

