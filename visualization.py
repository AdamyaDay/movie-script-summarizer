import matplotlib.pyplot as plt

def plot_emotions(emotions):
    
    emotion_map = {
        "Positive": 1,
        "Neutral": 0,
        "Negative": -1
    }

    values = [emotion_map[e] for e in emotions]

    plt.figure(figsize=(8,5))
    plt.plot(values, marker='o', linestyle='-')

    plt.title("Emotion Flow of Movie")
    plt.xlabel("Scene Number")
    plt.ylabel("Emotion")

    plt.yticks([-1, 0, 1], ["Negative", "Neutral", "Positive"])

    plt.grid()

    # Auto close after 3 sec
    plt.show()