# FAQ Knowledge Assistant

An NLP-powered FAQ chatbot built with Python and Streamlit as part of the CodeAlpha AI Internship.

## Project Overview

FAQ Knowledge Assistant answers user questions from a predefined FAQ knowledge base. It uses Natural Language Processing (NLP) preprocessing and TF-IDF vectorization with cosine similarity to identify the most relevant FAQ and return its answer.

## Features

- FAQ-based question answering
- Text preprocessing and normalization
- TF-IDF vectorization
- Cosine similarity matching
- Interactive Streamlit chat interface
- Clickable sample questions
- Chat history
- Clear conversation option
- Relevance threshold for unknown questions
- 27 FAQ entries covering AI and technology topics

## Technologies Used

- Python
- Streamlit
- NLTK
- Scikit-learn
- TF-IDF
- Cosine Similarity

## Project Structure

```text
CodeAlpha_FAQ_Chatbot/
├── app.py
├── main.py
├── requirements.txt
└── data/
    └── faqs.json
```

## Installation

Clone the repository:

```bash
git clone https://github.com/rabeesa-khan/CodeAlpha_FAQ_Chatbot.git
```

Navigate into the project directory:

```bash
cd CodeAlpha_FAQ_Chatbot
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Launch the Streamlit app:

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## How It Works

1. The user submits a question.
2. The question is cleaned and preprocessed.
3. Text is transformed into TF-IDF vectors.
4. Cosine similarity compares the submitted question with FAQ questions.
5. The most relevant FAQ answer is returned if the similarity score meets the configured threshold.
6. Otherwise, the chatbot returns a fallback response.

## Knowledge Base

The chatbot currently includes questions related to:

- Artificial Intelligence
- Machine Learning
- Natural Language Processing
- Python
- Deep Learning
- Generative AI
- Large Language Models
- APIs
- Data Science
- Computer Vision
- Automation

## Limitations

This chatbot uses a predefined FAQ dataset and similarity-based retrieval. It does not generate new answers like a generative AI model. Its accuracy depends on FAQ coverage, preprocessing and similarity matching.

## Internship

Developed as a project for the CodeAlpha AI Internship.

---

**Developer:** Rabeesa Khan