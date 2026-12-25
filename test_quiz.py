import copy
import os
import random
import tempfile
import unittest

import quiz

QUESTION = {"ask": "1 + 1?", "options": ["1", "2", "3"], "answer": "2"}
HERE = os.path.dirname(os.path.abspath(__file__))


class QuizTests(unittest.TestCase):
    def test_bundled_questions_are_valid(self):
        self.assertEqual(len(quiz.load_questions(os.path.join(HERE, "questions.json"))), 2)

    def test_check_rejects_bad_data(self):
        bad = [[], {}, {"t": []}, {"t": [{"ask": "x"}]}, {"t": ["x"]},
               {"t": [{"ask": "x", "options": ["a"], "answer": "b"}]}]
        for topics in bad:
            with self.subTest(topics=topics), self.assertRaises(quiz.QuizError):
                quiz.check(topics)

    def test_shuffle_leaves_the_original_alone(self):
        original = [copy.deepcopy(QUESTION) for _ in range(5)]
        before = copy.deepcopy(original)
        result = quiz.shuffled(original, rng=random.Random(1))
        self.assertEqual(original, before)
        self.assertNotEqual(result, before)
        self.assertEqual(sorted(result[0]["options"]), ["1", "2", "3"])

    def test_is_correct(self):
        self.assertTrue(quiz.is_correct(QUESTION, 2))
        for choice in (0, 1, 3, 4):
            self.assertFalse(quiz.is_correct(QUESTION, choice))

    def test_scores_keep_the_best(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "s.json")
            self.assertTrue(quiz.save_best(path, "t", "Riya", 50))
            self.assertFalse(quiz.save_best(path, "t", "Riya", 50))
            self.assertTrue(quiz.save_best(path, "t", "Aman", 75))
            self.assertEqual(quiz.leaderboard(quiz.load_scores(path), "t"),
                             [("Aman", 75), ("Riya", 50)])

    def test_missing_and_broken_files(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "q.json")
            self.assertEqual(quiz.load_scores(path), {})
            with self.assertRaises(quiz.QuizError):
                quiz.load_questions(path)
            with open(path, "w") as file:
                file.write("{broken")
            with self.assertRaises(quiz.QuizError):
                quiz.load_questions(path)
            with self.assertRaises(quiz.QuizError):
                quiz.load_scores(path)


if __name__ == "__main__":
    unittest.main()
