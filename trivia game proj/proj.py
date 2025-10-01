import random
questions = {
    "What is the key to success?": "Hard work and perseverance.",
    "Who was the first president of the United States?": "George Washington.",
    "What is the capital of France?": "Paris",
    "What is the largest planet in our solar system?": "Jupiter.",
    "What is the chemical symbol for water?": "H2O.",
    "Who wrote 'Romeo and Juliet'?": "William Shakespeare.",
    "What is the smallest prime number?": "2.",
    "What year did the Titanic sink?": "1912.",
    "What is the hardest natural substance on Earth?": "Diamond.",
    "What is the main ingredient in guacamole?": "Avocado.",
    "Who painted the Mona Lisa?": "Leonardo da Vinci.",
    "What is the largest mammal in the world?": "Blue whale.",

}
def python_trivia_game():
    questions_list = list(questions.keys())
    total_questions = 5
    score = 0
    selected_questions = random.sample(questions_list, total_questions)
    
    for idx, question in enumerate(selected_questions):
        print(f"{idx + 1}. {question}")
        user_answer = input("Your answer: ").strip().capitalize().casefold

        correct_answer = questions[question].strip().capitalize().casefold()
        if user_answer == correct_answer.capitalize().casefold():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer is: {correct_answer}\n")

    print(f"Your final score is {score} out of {total_questions}.")


python_trivia_game()