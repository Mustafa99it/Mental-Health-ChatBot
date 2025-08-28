import random
import nltk
from textblob import TextBlob
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet

responses = {
    "stress": [
        "It's okay to feel stressed. Deep breaths help.",
        "Try journaling or light exercise.",
        "You’re doing your best, and that’s enough."
    ],
    "anxiety": [
        "Anxiety is tough, but you're not alone.",
        "Try breathing exercises or writing your thoughts.",
        "Talking to someone might really help."
    ],
    "sleep": [
        "Avoid screens before bed.",
        "Try calming sounds or white noise.",
        "Keep a consistent sleep schedule."
    ],
    "depression": [
        "You matter. It's okay to ask for help.",
        "Even small steps forward are progress.",
        "You're not alone — reach out to someone you trust."
    ],
    "default": [
        "I'm here for you. Tell me more.",
        "Thanks for opening up. What’s on your mind?",
        "That sounds tough. Want to talk more about it?"
    ]
}

lemmatizer = WordNetLemmatizer()

def get_wordnet_pos(tag):
    if tag.startswith('J'):
        return wordnet.ADJ
    elif tag.startswith('V'):
        return wordnet.VERB
    elif tag.startswith('N'):
        return wordnet.NOUN
    elif tag.startswith('R'):
        return wordnet.ADV
    else:
        return wordnet.NOUN  # الافتراضي
    
def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity  # بين -1 (سلبي) و +1 (إيجابي)
    
    if polarity > 0.3:
        return "positive"
    elif polarity < -0.3:
        return "negative"
    else:
        return "neutral"


def generate_bot_response(user_input):
    # تحليل المشاعر أولاً
    sentiment = analyze_sentiment(user_input)

    # التعامل مع المشاعر إذا لم تُذكر كلمة مفتاحية
    if sentiment == "positive":
        return "I'm really glad you're feeling good! 😊"
    elif sentiment == "negative":
        return "I'm sorry to hear that. Want to talk more about it?"
    elif sentiment == "neutral":
        return "Thanks for sharing that with me. 💬"

    # تحويل الكلام إلى كلمات مفتاحية
    user_input = user_input.lower()
    words = word_tokenize(user_input)
    pos_tags = nltk.pos_tag(words)
    lemmas = [lemmatizer.lemmatize(word, get_wordnet_pos(tag)) for word, tag in pos_tags]

    # التحقق من الكلمات المفتاحية
    for keyword in responses:
        if keyword in lemmas:
            return random.choice(responses[keyword])

    # إذا لم يتم العثور على كلمة مفتاحية ولا مشاعر واضحة
    return random.choice(responses["default"])

