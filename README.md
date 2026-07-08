Rule Based Ai Chatbot: 

## 📌 Project Overview

This project is a **Rule-Based AI Chatbot** designed to handle user inquiries through a deterministic, logic-driven architecture. Unlike generative AI models that predict the next word, this chatbot relies on predefined conversational flows, keyword matching, and regular expressions (Regex) to map user intents to highly accurate, hardcoded responses.

This approach ensures **100% predictable, safe, and hallucination-free** interactions, making it highly effective for domain-specific applications such as customer support routing, FAQ automation, and structured data collection.

## ⚙️ How It Works (The Logic Engine)

The chatbot operates on a strict **Input-Process-Output (IPO)** model:

1. **Input (Parsing):** The user submits a natural language query.
2. **Process (Intent Matching):** The engine normalizes the text (lowercasing, punctuation removal) and scans it using:
* **Exact Keyword Extraction:** Looking for specific trigger words (e.g., "refund", "hours", "pricing").
* **Pattern Recognition (Regex):** Identifying structured data like order numbers or email addresses.
* **Fallback Logic:** A default safety net when the user's input does not match any known rules.


3. **Output (Response Generation):** The bot fetches the corresponding pre-approved response from its rule dictionary and returns it to the user.

## ✨ Key Features

* **Deterministic Responses:** Guarantees accurate and brand-safe answers without the risk of AI hallucinations.
* **Rapid Keyword Routing:** Instantly categorizes user intent based on weighted keywords and synonyms.
* **Regex Integration:** Capable of validating structured inputs like account numbers or dates.
* **Extensible Rule Dictionary:** Conversational rules are stored in a modular format (e.g., JSON or dictionaries), making it incredibly easy to add new intents without rewriting the core logic.
* **Graceful Fallbacks:** Intelligently handles misunderstood queries by guiding the user back to supported topics or escalating to a human agent.

## 🛠️ Tech Stack

* **Language:** Python
* **Core Libraries:** * `re` (for Regular Expressions and pattern matching)
* `json` (for storing the conversational rules and intent map)
* `string` (for text normalization and preprocessing)


* **Architecture:** State-machine logic and decision trees.

## 🚀 Future Enhancements

*(Optional: You can keep this section to show you are thinking ahead!)*

* Integration with a spelling correction library to handle typos before keyword matching.
* Connecting the bot to a lightweight frontend UI (like Streamlit, Gradio, or Flask).
* Transitioning to a hybrid model (adding basic NLP libraries like NLTK or spaCy for better entity recognition while keeping the rule-based response generation).
