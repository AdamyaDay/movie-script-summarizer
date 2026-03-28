import pysrt
import re

def load_and_clean(file_path):
    subs = pysrt.open(file_path)
    
    cleaned = []

    for sub in subs:
        text = sub.text
        
        # remove HTML tags
        text = re.sub(r'<.*?>', '', text)
        
        # remove special characters
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        
        # lowercase
        text = text.lower()
        
        cleaned.append(text)
    
    return cleaned


def create_scenes(cleaned, scene_size=1):
    scenes = []
    
    for i in range(0, len(cleaned), scene_size):
        scene = " ".join(cleaned[i:i+scene_size])
        scenes.append(scene)
    
    return scenes