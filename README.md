# Spam Detection Project

## Quick Start (Direct Terminal Run)

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. **CLI Mode (Direct run - No browser needed)**:
   ```
   python spam_cli.py
   ```
   - Interactive: Type messages, get spam/ham prediction.
   - `python spam_cli.py -m "your message"`
   - `python spam_cli.py -f file.txt`

3. **Web App (Streamlit)**:
   ```
   streamlit run app.py
   ```
   Open http://localhost:8501

## Setup Virtual Environment (Recommended)

```
python -m venv spam_env
spam_env\Scripts\activate
pip install -r requirements.txt
```

## Train Model (if needed)

Run `spam_detection.ipynb` to generate models (.pkl files).

## Files
- `spam_cli.py`: Terminal CLI predictor ✅ **Direct run ready**
- `app.py`: Streamlit web app
- Models: `svm_spam_model.pkl`, `tfidf_vectorizer.pkl`
- 98%+ accuracy SVM + TF-IDF

**CLI is ready for direct terminal execution!**
