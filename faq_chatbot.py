import pandas as pd
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')
nltk.download('stopwords')

# Load FAQ data
faq_data = pd.read_csv("faq_data.csv")

# Preprocessing function
def preprocess(text):
    tokens = nltk.word_tokenize(text.lower())
    stop_words = set(stopwords.words("english"))
    tokens = [word for word in tokens if word.isalnum() and word not in stop_words]
    return " ".join(tokens)

faq_data["processed_question"] = faq_data["question"].apply(preprocess)

def get_response(user_input):
    user_processed = preprocess(user_input)
    all_questions = faq_data["processed_question"].tolist()
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(all_questions + [user_processed])
    similarities = cosine_similarity(vectors[-1], vectors[:-1])
    best_match_index = similarities.argmax()
    best_score = similarities[0][best_match_index]

    if best_score > 0.3:
        return faq_data["answer"].iloc[best_match_index]
    else:
        return "Sorry, I couldn’t find a relevant answer."
