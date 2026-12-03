
# FAQ Knowledge Assistant

An NLP-based FAQ chatbot that answers questions about Artificial Intelligence, Machine Learning, Natural Language Processing, Python, and related technology topics.

## Live Demo

Try the chatbot here:

[FAQ Knowledge Assistant](https://faq-knowledge-assistant.streamlit.app/)

## Overview

FAQ Knowledge Assistant is a retrieval-based chatbot that matches user questions with relevant answers from a curated FAQ knowledge base.

Instead of generating new answers using a large language model, it uses Natural Language Processing techniques to identify the most relevant FAQ.

## Features

- 27 curated FAQ entries
- Text preprocessing and normalization
- TF-IDF vectorization
- Cosine similarity for question matching
- Similarity threshold for answer selection
- Fallback response for unrelated questions
- Interactive Streamlit interface
- Conversation history and clear-chat option
- Suggested questions for quick interaction

## Technologies Used

- Python
- Streamlit
- NLTK
- Scikit-learn
- TF-IDF
- Cosine Similarity

## How It Works

1. The user enters a question.
2. The question is preprocessed and normalized.
3. TF-IDF converts the text into numerical vectors.
4. Cosine similarity compares the user's question with FAQ questions.
5. The chatbot returns the answer with the best relevant match.
6. If the similarity score is below the configured threshold, the chatbot returns a fallback response.

## Project Structure

```text
CodeAlpha_FAQ_Chatbot/
│
├── app.py
├── main.py
├── data/
│   └── faqs.json
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rabeesa-khan/CodeAlpha_FAQ_Chatbot.git
```

### 2. Navigate to the project directory

```bash
cd CodeAlpha_FAQ_Chatbot
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Limitations

- The chatbot answers questions covered by its FAQ knowledge base.
- It does not generate completely new answers like a generative AI model.
- Answer quality depends on the FAQ data and similarity matching.
- Questions outside the knowledge base may receive a fallback response.

## Author

**Rabeesa Khan**

GitHub: [rabeesa-khan](https://github.com/rabeesa-khan)

## Project

Developed as an NLP FAQ chatbot project using Python and Streamlit.
