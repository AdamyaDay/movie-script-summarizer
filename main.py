import os
from preprocessing import load_and_clean, create_scenes
from emotion import detect_emotions
from summarizer import summarize_text
from visualization import plot_emotions

# Get .srt files
files = [f for f in os.listdir("data") if f.endswith(".srt")]

print("Available subtitle files:\n")

for i, file in enumerate(files):
    print(f"{i+1}. {file}")

choice = int(input("\nSelect a file number: "))

if choice < 1 or choice > len(files):
    print("Invalid choice!")
    exit()

file_path = "data/" + files[choice - 1]

print(f"\nYou selected: {files[choice - 1]}\n")

# Step 1: Clean
cleaned = load_and_clean(file_path)

# Step 2: Scenes
scenes = create_scenes(cleaned, scene_size=1)

print("\nScenes:\n")
for i, scene in enumerate(scenes[:5]):
    print(f"Scene {i+1}: {scene}\n")

# Step 3: Emotion
emotions = detect_emotions(scenes)

print("\nEmotion per Scene:\n")
for i in range(len(emotions)):
    print(f"Scene {i+1}: {emotions[i]}")

# Step 4: Summary
summary = summarize_text(scenes)

print("\nMovie Summary:\n")
print(summary)

# Step 5: Graph
plot_emotions(emotions)