import random
import re
from collections import Counter

def extract_key_terms(text, num_terms=10):
    """
    Extract important words from text as key terms for quiz.
    We can use simple frequency-based selection.
    """
    # Remove punctuation
    words = re.findall(r'\b\w+\b', text.lower())
    
    # Count frequency
    word_counts = Counter(words)
    
    # Remove common stopwords
    stopwords = set([
        "the", "is", "and", "to", "in", "of", "for", "on", "with", "a", "an",
        "this", "that", "as", "are", "by", "be", "or", "from", "at", "it", "its"
    ])
    
    filtered = [word for word, count in word_counts.most_common() if word not in stopwords and len(word) > 3]
    
    return filtered[:num_terms]

def generate_offline_quiz(text, questions_per_chunk=3):
    """
    Generate offline quiz for a text chunk.
    Returns a list of dictionaries: {question, answer, options}
    """
    key_terms = extract_key_terms(text, num_terms=questions_per_chunk*2)  # more terms to choose from
    quiz = []

    for i in range(min(questions_per_chunk, len(key_terms))):
        answer = key_terms[i]
        # Replace the first occurrence in the text with blank
        question_text = re.sub(r'\b{}\b'.format(re.escape(answer)), "____", text, count=1)
        
        # Generate 3 random distractors
        distractors = random.sample([w for w in key_terms if w != answer], min(3, len(key_terms)-1))
        options = distractors + [answer]
        random.shuffle(options)
        
        quiz.append({
            "question": question_text[:200] + "...",  # limit preview length
            "answer": answer,
            "options": options
        })
    
    return quiz
