from textblob import TextBlob


def analyze_text(text):
    """Analyze sentiment of a single text string."""
    blob = TextBlob(text)
    polarity = round(blob.sentiment.polarity, 3)
    subjectivity = round(blob.sentiment.subjectivity, 3)

    if polarity > 0.1:
        label = "positive"
    elif polarity < -0.1:
        label = "negative"
    else:
        label = "neutral"

    return {
        "text": text,
        "polarity": polarity,
        "subjectivity": subjectivity,
        "sentiment": label,
    }


def analyze_batch(texts):
    """Analyze sentiment for a list of texts."""
    return [analyze_text(t) for t in texts]


def get_summary(results):
    """Get aggregate stats from a list of analysis results."""
    if not results:
        return {}

    polarities = [r["polarity"] for r in results]
    counts = {"positive": 0, "negative": 0, "neutral": 0}
    for r in results:
        counts[r["sentiment"]] += 1

    return {
        "total": len(results),
        "avg_polarity": round(sum(polarities) / len(polarities), 3),
        "avg_subjectivity": round(
            sum(r["subjectivity"] for r in results) / len(results), 3
        ),
        "most_positive": max(results, key=lambda r: r["polarity"])["text"],
        "most_negative": min(results, key=lambda r: r["polarity"])["text"],
        "counts": counts,
    }
