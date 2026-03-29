# Sentiment Analyzer

A Python sentiment analysis tool powered by NLP with a Flask web interface.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000?style=flat-square&logo=flask&logoColor=white)
![NLP](https://img.shields.io/badge/NLP-TextBlob-blueviolet?style=flat-square)

## Features

- Analyze sentiment of any text (positive, negative, neutral)
- Polarity and subjectivity scoring
- Batch text analysis
- Aggregate summary statistics
- Clean web UI with color-coded results
- REST API endpoint

## Getting Started

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt')"

# Run the app
python app.py
```

Open [http://localhost:5000](http://localhost:5000) in your browser.

## API Usage

```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "I love this product! It works amazingly well."}'
```

Response:
```json
{
  "polarity": 0.625,
  "subjectivity": 0.6,
  "sentiment": "positive"
}
```

## Tech Stack

- **Backend:** Python, Flask
- **NLP:** TextBlob, NLTK
- **Data:** Pandas, Matplotlib

## License

MIT
