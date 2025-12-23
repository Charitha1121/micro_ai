# quiz_generator.py

import re

def generate_offline_quizzes(text):
    """
    Simple offline quiz generator:
    Splits text into sentences and creates basic questions.
    """
    sentences = re.split(r'(?<=[.!?]) +', text)  # split by sentence
    quizzes = []

    for i, sentence in enumerate(sentences):
        if len(sentence.split()) > 5:  # skip very short sentences
            question = f"What is the meaning of: '{sentence[:50]}...'?"
            answer = sentence
            quizzes.append({"question": question, "answer": answer})
    
    return quizzes
