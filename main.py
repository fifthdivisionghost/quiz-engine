import quiz

QUESTIONS, SCORES = "questions.json", "scores.json"


def read_choice(prompt, limit):
    while True:
        try:
            choice = int(input(prompt))
        except ValueError:
            print("Enter a number.")
            continue
        if 1 <= choice <= limit:
            return choice
        print(f"Choose from 1 to {limit}.")


def ask_all(questions):
    correct = 0
    for number, question in enumerate(questions, start=1):
        print(f"\nQ{number}. {question['ask']}")
        for i, option in enumerate(question["options"], start=1):
            print(f"   {i}) {option}")
        if quiz.is_correct(question, read_choice("Answer: ", len(question["options"]))):
            correct += 1
            print("Correct!")
        else:
            print(f"The answer is {question['answer']}.")
    return correct


def main():
    try:
        topics = quiz.load_questions(QUESTIONS)
        quiz.load_scores(SCORES)
    except quiz.QuizError as error:
        print(f"Cannot start: {error}.")
        return
    name = input("Your name: ").strip().title() or "Player"
    names = list(topics)
    for i, topic in enumerate(names, start=1):
        print(f"{i}) {topic}")
    topic = names[read_choice("Topic: ", len(names)) - 1]
    questions = quiz.shuffled(topics[topic])
    correct = ask_all(questions)
    percent = round(100 * correct / len(questions))
    print(f"\n{name}, you scored {correct}/{len(questions)} ({percent}%).")
    if quiz.save_best(SCORES, topic, name, percent):
        print("New personal best!")
    print(f"\nLeaderboard: {topic}")
    for place, (player, best) in enumerate(quiz.leaderboard(quiz.load_scores(SCORES), topic), 1):
        print(f"{place}. {player:<12}{best:>4}%")


if __name__ == "__main__":
    main()
