from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Questions the AI agent can recognize.
questions = [
    "What is Python?",
    "What is DBMS?",
    "What is Artificial Intelligence?",
    "What is Machine Learning?",
    "How can I prepare for exams?",
    "What skills are needed for internships?"
]

# Answers returned for the closest matching question.
answers = [
    "Python is a popular programming language used for web development, AI and data science.",
    "DBMS stands for Database Management System. It is used to store, manage and retrieve data.",
    "Artificial Intelligence is a technology that allows machines to perform tasks that normally require human intelligence.",
    "Machine Learning is a part of AI that helps computers learn from data and make predictions.",
    "Prepare a timetable, study important topics, practise questions and revise regularly.",
    "Learn Python, SQL, communication skills, problem-solving and basic project development."
]

# Convert the stored questions into TF-IDF numerical vectors.
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


def get_answer(user_question):
    """Return the answer for the most similar stored question."""
    user_vector = vectorizer.transform([user_question])
    similarity = cosine_similarity(user_vector, question_vectors)
    best_match = similarity.argmax()
    score = similarity[0][best_match]

    if score < 0.15:
        return (
            "Sorry, I couldn't understand your question. Please ask about "
            "studies, exams or career guidance."
        )

    return answers[best_match]


if __name__ == "__main__":
    print("====================================")
    print("   STUDENT ASSISTANCE AI AGENT")
    print("====================================")
    print("Type 'exit' to stop the chatbot.")

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == "exit":
            print("AI Agent: Goodbye! Happy learning.")
            break

        print("AI Agent:", get_answer(user_input))
