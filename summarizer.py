from transformers import pipeline

# Load model once
generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

def summarize_text(scenes):

    # Join and clean input
    text = " ".join(scenes)

    if len(text.split()) < 30:
        return "Not enough data to generate a meaningful summary."

    # Remove repeated words
    words = text.split()
    cleaned_text = " ".join(dict.fromkeys(words))

    # FINAL PROMPT
    prompt = f"""
Write a short movie summary.

Start with: "The story follows a person..."
Focus on emotional struggles and personal growth.
Use one consistent subject.
Do not repeat ideas.
Do not include dialogue.
Make it clear and meaningful.

{cleaned_text}
"""

    # Generate summary
    result = generator(
        prompt,
        max_length=70,
        min_length=40,
        do_sample=False,
        num_beams=4,
        repetition_penalty=2.2,
        no_repeat_ngram_size=3
    )

    return result[0]['generated_text']