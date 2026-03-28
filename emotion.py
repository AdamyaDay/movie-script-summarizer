from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def detect_emotions(scenes):
    emotions = []

    for scene in scenes:
        score = analyzer.polarity_scores(scene)

        if score['compound'] >= 0.05:
            emotion = "Positive"
        elif score['compound'] <= -0.05:
            emotion = "Negative"
        else:
            emotion = "Neutral"

        emotions.append(emotion)

    return emotions