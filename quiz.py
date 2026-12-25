"""A quiz loaded from nested JSON, with a saved leaderboard."""
import copy
import json
import random


class QuizError(Exception):
    pass


def load_questions(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            topics = json.load(file)
    except FileNotFoundError:
        raise QuizError(f"{path} was not found")
    except json.JSONDecodeError:
        raise QuizError(f"{path} is not valid JSON")
    check(topics)
    return topics


def check(topics):
    if not isinstance(topics, dict) or not topics:
        raise QuizError("expected at least one topic")
    for topic, questions in topics.items():
        if not isinstance(questions, list) or not questions:
            raise QuizError(f"{topic} has no questions")
        for question in questions:
            if not isinstance(question, dict) or not {"ask", "options", "answer"} <= set(question):
                raise QuizError(f"a {topic} question is missing a field")
            if question["answer"] not in question["options"]:
                raise QuizError(f"a {topic} answer is not one of its options")


def shuffled(questions, *, rng=random):
    """A shuffled deep copy, so the loaded questions keep their order."""
    result = copy.deepcopy(questions)
    rng.shuffle(result)
    for question in result:
        rng.shuffle(question["options"])
    return result


def is_correct(question, choice):
    """choice is the option number shown to the player, starting at 1."""
    return 1 <= choice <= len(question["options"]) and \
        question["options"][choice - 1] == question["answer"]


def load_scores(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            scores = json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        raise QuizError(f"{path} is not valid JSON")
    if not isinstance(scores, dict):
        raise QuizError(f"{path} does not hold scores")
    return scores


def save_best(path, topic, name, percent):
    """Store the score if it beats the player's best. Return True if it did."""
    scores = load_scores(path)
    board = scores.setdefault(topic, {})
    if percent <= board.get(name, -1):
        return False
    board[name] = percent
    with open(path, "w", encoding="utf-8") as file:
        json.dump(scores, file, indent=2)
    return True


def leaderboard(scores, topic):
    return sorted(scores.get(topic, {}).items(), key=lambda pair: (-pair[1], pair[0]))
