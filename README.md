# 🎬 Movie Script Summarizer & Emotion Analyzer

This project analyzes movie or TV subtitle files (.srt) to extract meaningful insights using AI.  
It performs **emotion analysis across scenes** and generates a **narrative-style summary** from raw dialogue.

The system uses NLP techniques along with a transformer-based model to convert fragmented dialogue into a clear story understandable without prior context.

---

## 🚀 Features
- Subtitle (.srt) file processing and cleaning  
- Scene-wise segmentation of dialogue  
- Emotion detection using sentiment analysis  
- Emotion flow visualization using graphs  
- AI-based narrative summary generation  
- Prompt-engineered summarization for improved output  

---

## 🧠 Technologies Used
- Python  
- Natural Language Processing (NLP)  
- Transformers (FLAN-T5)  
- VADER Sentiment Analysis  
- Matplotlib  

---

## 📦 Installation

Install required libraries:

```
pip install -r requirements.txt
```
Or manually:
```
pip install pysrt vaderSentiment transformers matplotlib
```

---

## ▶️ Usage

Run the Program:
```
python main.py
```

---

## 📂 Input
- Place the subtitle file in ```data/``` folder
- Supported Format ```.srt```
  Example:
  ```
  data/
    1_sample.srt
    2_sample_big.srt
  ```

---

## 📊 Output
- Scene-wise emotion classification (Positive / Neutral / Negative)
- Emotion trend graph
- Narrative movie/episode summary

---

## ⚙️ How It Works
1. Preprocessing
     - Reads subtitle file using ```pysrt```
     - Cleans text (removes symbols, lowercases)
2. Scene Creation
     - Splits dialogue into smaller segments (scenes)
3. Emotion Analysis
     - Uses VADER to calculate sentiment scores
     - Classifies each scene 
4. Summarization
     - Uses transformer model (FLAN-T5)
     - Converts dialogue into narrative summary using prompt engineering 
5. Visualization
     - Plots emotion flow using Matplotlib
  
---

## 📁 Project Structure
```
movie-script-summarizer/
│
├── data/                 Subtitle files
├── main.py               Main execution file
├── preprocessing.py      Cleaning and scene creation
├── emotion.py            Sentiment analysis
├── summarizer.py         AI-based summarization
├── visualization.py      Graph plotting
├── requirements.txt      Dependencies
├── README.md             Documentation
```

---

## ⚠️ Known Limitations
- Subtitle data lacks full context (may affect summary quality)
- Dialogue-heavy shows may produce generic summaries
- Model has input length limitations
- Output depends on quality of subtitle file

---

## 🔮 Future Improvements
- Use long-context models for better summaries
- Character name detection
- Multi-model comparison (BART vs FLAN-T5)
- GUI-based interface
- Real-time subtitle processing
- Improved scene segmentation

---

## 👨‍💻 Author
**Adamya Srivastava**

B.Tech Electronics and Communication Engineering
