# Student Assistance AI Agent

A beginner-friendly, software-based student help project built with Python, Flask and Scikit-learn.

## Features
- Answers basic questions about Python, DBMS, Artificial Intelligence and Machine Learning.
- Gives simple exam preparation suggestions.
- Gives basic internship skill guidance.
- Uses TF-IDF and cosine similarity to find the closest stored question.
- Provides a simple web interface using Flask.

## Project structure
```text
Student_Assistance_AI_Agent/
├── app.py
├── chatbot.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── screenshots/
```

## Run on Windows

Open this project folder in VS Code. Open Terminal > New Terminal and run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

If PowerShell blocks activation, run this once in that terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

When Flask starts, open this address in your browser:

```text
http://127.0.0.1:5000
```

Keep the terminal running while using the website. Press `Ctrl+C` in the terminal to stop the server.

## Run the chatbot in the terminal (optional)

```powershell
python chatbot.py
```

## How the AI matching works

1. The agent stores a small set of example questions and their answers.
2. TF-IDF converts the stored questions into numerical vectors.
3. The user's question is converted using the same vectorizer.
4. Cosine similarity compares the user's question with the stored questions.
5. The agent returns the answer for the closest match. If the similarity is too low, it asks the user to try a supported topic.

## Note
This is a small educational prototype. Its answers come from the question-and-answer examples in `chatbot.py`; it is not connected to the internet or a large language model. Add more question-and-answer examples to expand its knowledge.
