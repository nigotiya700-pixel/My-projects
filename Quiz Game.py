def run_quiz():
    questions = [
        {"question": "What is the capital of France?", "answer": "paris"},
        {"question": "Which planet is known as the Red Planet?", "answer": "mars"},
        {"question": "What is 2 + 2?", "answer": "4"},
        {"question": "What is the largest ocean on Earth?", "answer": "pacific"},
        {"question": "What is Chemical Formulae of Water", "answer": "h2o"},
        {"question": "Baby Pandas Are called", "answer": "cubs"},
        {"question": "Father of Indian Nation", "answer": "mahatma gandhi"}
    ]

    score = 0
    print("Welcome to the Python Quiz Game!")

    for q_data in questions:
        user_answer = input(q_data["question"] + " ").strip().lower()
        if user_answer == q_data["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. The correct answer was: {q_data['answer']}")

    print("\nQuiz completed!")
    print(f"Your final score is: {score}/{len(questions)}")

if __name__ == "__main__":
    run_quiz()