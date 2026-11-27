import json
import re
from pathlib import Path

from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# =========================================================
# CONFIGURATION
# =========================================================

BASE_DIR = Path(__file__).resolve().parent
FAQ_FILE = BASE_DIR / "data" / "faqs.json"

FALLBACK_ANSWER = (
    "Sorry, I don't have a relevant answer to that question."
)

MINIMUM_SCORE = 0.22

stemmer = PorterStemmer()


# =========================================================
# ALIASES
# =========================================================

ALIASES = {
    "ai": "artificial intelligence",
    "ml": "machine learning",
    "nlp": "natural language processing",
    "api": "application programming interface",
    "cv": "computer vision",
    "dl": "deep learning",
    "llm": "large language model",
}


# =========================================================
# PHRASE NORMALIZATION
# =========================================================

SYNONYMS = [
    (
        r"\bcomputers?\s+(become|are|get)\s+intelligent\b",
        "artificial intelligence",
    ),
    (
        r"\bhow\s+(can|do)\s+computers?\s+(become|get)\s+intelligent\b",
        "artificial intelligence",
    ),
    (
        r"\bmake\s+computers?\s+intelligent\b",
        "artificial intelligence",
    ),
    (
        r"\bmachines?\s+(learn|learning)\s+from\s+examples\b",
        "machine learning",
    ),
    (
        r"\bunderstand\s+(human\s+)?language\b",
        "natural language processing",
    ),
    (
        r"\bcomputers?\s+(understand|understanding)\s+(human\s+)?language\b",
        "natural language processing",
    ),
    (
        r"\b(create|creates|creating|generate|generates|generating)\s+(new\s+)?text\s+and\s+images\b",
        "generative ai",
    ),
    (
        r"\btechnology\s+(that\s+)?(creates|generates)\s+(new\s+)?text\s+and\s+images\b",
        "generative ai",
    ),
]


# =========================================================
# STOP WORDS
# =========================================================

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were",
    "be", "been", "being", "do", "does", "did",
    "what", "which", "who", "whom", "whose",
    "how", "why", "when", "where",
    "can", "could", "should", "would", "will",
    "may", "might", "must",
    "and", "or", "but", "if", "then",
    "of", "to", "in", "on", "for", "with",
    "from", "by", "at", "as", "into",
    "about", "through", "after", "before",
    "between", "under", "over",
    "their", "they", "them", "these", "those",
    "this", "that", "it", "its",
    "i", "you", "he", "she", "we",
    "my", "your", "our",
    "describe", "define", "meaning",
    "simple", "words", "please",
}


# =========================================================
# FAQ LOADING
# =========================================================

def load_faqs():
    """Load FAQ data from the JSON knowledge base."""

    if not FAQ_FILE.exists():
        raise FileNotFoundError(
            f"FAQ file not found: {FAQ_FILE}"
        )

    with open(FAQ_FILE, "r", encoding="utf-8") as file:
        faqs = json.load(file)

    if not isinstance(faqs, list):
        raise ValueError(
            "FAQ JSON must contain a list of questions and answers."
        )

    for faq in faqs:
        if "question" not in faq or "answer" not in faq:
            raise ValueError(
                "Each FAQ must contain 'question' and 'answer' fields."
            )

    return faqs


# =========================================================
# NLP PREPROCESSING
# =========================================================

def preprocess(text):
    """Clean, normalize, tokenize and stem text."""

    text = text.lower().strip()

    # Normalize known phrases
    for pattern, replacement in SYNONYMS:
        text = re.sub(
            pattern,
            replacement,
            text,
            flags=re.IGNORECASE,
        )

    # Expand abbreviations
    for abbreviation, full_form in ALIASES.items():
        text = re.sub(
            rf"\b{re.escape(abbreviation)}\b",
            full_form,
            text,
        )

    # Tokenization
    tokens = re.findall(r"[a-z]+", text)

    # Stop-word removal and stemming
    processed_tokens = []

    for token in tokens:
        if token not in STOP_WORDS:
            processed_tokens.append(stemmer.stem(token))

    return processed_tokens


# =========================================================
# TF-IDF INDEX
# =========================================================

def build_index(faqs):
    """Create a TF-IDF index from FAQ questions."""

    questions = [
        faq["question"]
        for faq in faqs
    ]

    vectorizer = TfidfVectorizer(
        tokenizer=preprocess,
        token_pattern=None,
        lowercase=False,
        ngram_range=(1, 2),
    )

    question_vectors = vectorizer.fit_transform(questions)

    return vectorizer, question_vectors


# =========================================================
# INTENT MATCHING
# =========================================================

def match_intent(user_question, faqs):
    """
    Recognize common paraphrased questions
    and return the relevant FAQ answer.
    """

    question = user_question.lower().strip()

    intent_rules = [
        {
            "patterns": [
                r"\bcomputers?\s+(become|are|get)\s+intelligent\b",
                r"\bhow\s+(can|do)\s+computers?\s+(become|get)\s+intelligent\b",
                r"\bmake\s+computers?\s+intelligent\b",
                r"\bhow\s+.*computers?.*intelligent\b",
            ],
            "target": "artificial intelligence",
        },
        {
            "patterns": [
                r"\bcomputers?\s+(understand|understanding)\s+(human\s+)?language\b",
                r"\b(understand|understanding)\s+(human\s+)?language\b",
                r"\bhow\s+.*understand.*language\b",
            ],
            "target": "natural language processing",
        },
        {
            "patterns": [
                r"\b(create|creates|creating|generate|generates|generating)\s+(new\s+)?text\s+and\s+images\b",
                r"\btechnology\s+.*text\s+and\s+images\b",
                r"\btext\s+and\s+images\b",
            ],
            "target": "generative ai",
        },
    ]

    for rule in intent_rules:
        for pattern in rule["patterns"]:
            if re.search(pattern, question, flags=re.IGNORECASE):

                target = rule["target"]

                # Locate the FAQ corresponding to the matched intent
                for faq in faqs:
                    faq_question = faq["question"].lower()

                    if target in faq_question:
                        return faq["answer"]

    return None


# =========================================================
# ANSWER ENGINE
# =========================================================

def get_answer(
    user_question,
    faqs,
    vectorizer,
    question_vectors,
):
    """Find the most relevant FAQ answer."""

    if not user_question or not user_question.strip():
        return "Please enter a question."

    # 1. Intent matching for known paraphrases
    intent_answer = match_intent(user_question, faqs)

    if intent_answer is not None:
        return intent_answer

    # 2. TF-IDF similarity matching for general questions
    question_vector = vectorizer.transform(
        [user_question]
    )

    similarities = cosine_similarity(
        question_vector,
        question_vectors,
    )[0]

    best_index = similarities.argmax()
    best_score = similarities[best_index]

    # 3. Reject unrelated questions
    if best_score < MINIMUM_SCORE:
        return FALLBACK_ANSWER

    # 4. Return the most relevant FAQ answer
    return faqs[best_index]["answer"]


# =========================================================
# TERMINAL CHATBOT
# =========================================================

def main():
    """Run the FAQ chatbot in the terminal."""

    print("=" * 55)
    print("           FAQ KNOWLEDGE ASSISTANT")
    print("=" * 55)

    try:
        faqs = load_faqs()

        vectorizer, question_vectors = build_index(faqs)

    except Exception as error:
        print(f"\nError loading chatbot: {error}")
        return

    print(f"\nKnowledge base loaded: {len(faqs)} FAQs")
    print("Ask questions about AI, ML, Python and technology.")
    print("Type 'exit' to quit.")
    print("-" * 55)

    while True:
        user_question = input("\nYou: ").strip()

        if user_question.lower() in {"exit", "quit"}:
            print("\nChatbot: Goodbye!")
            break

        if not user_question:
            print("Chatbot: Please enter a question.")
            continue

        answer = get_answer(
            user_question,
            faqs,
            vectorizer,
            question_vectors,
        )

        print(f"\nChatbot: {answer}")


# =========================================================
# ENTRY POINT
# =========================================================

if __name__ == "__main__":
    main()