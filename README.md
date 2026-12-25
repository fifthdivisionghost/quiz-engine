<div align="center">

# 🎯 Quiz Engine

**A terminal quiz that loads questions from JSON, shuffles them and keeps a leaderboard.**

<a href="https://github.com/fifthdivisionghost/quiz-engine/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/quiz-engine/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-fb923c?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-fb923c?style=flat-square">

<img src="assets/demo.svg" alt="Quiz Engine running in a terminal">

</div>

## ✨ Features

- Add topics and questions by editing `questions.json`
- Questions and options are shuffled on every run
- Leaderboard keeps each player's best score per topic

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/quiz-engine.git
cd quiz-engine
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`Nested JSON` · `Shallow and deep copy` · `Custom exceptions` · `Keyword-only arguments` · `Sets`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`questions.json`](questions.json) | Topics and questions |
| [`quiz.py`](quiz.py) | The logic, with no input or printing |
| [`test_quiz.py`](test_quiz.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
