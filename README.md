# 🎅 Secret Santa, Sorted

**Make Secret Santa simple, fun, and fair.**

Secret Santa, Sorted is a Python-based web application that helps groups organize Secret Santa gift exchanges. Create a group, add participants, set gift rules, generate assignments, and reveal each person's secret recipient through an interactive card-reveal experience.

## ✨ Features

- **Group Setup** – Create a draw with a group name and gift budget.
- **Participant Management** – Add participants individually and manage the roster.
- **Gift Rules** – Configure exclusions to prevent specific pairings.
- **Fair Assignments** – Generate valid Secret Santa assignments while preventing self-assignment.
- **Interactive Reveal** – Reveal recipients one at a time using a card-flip experience.
- **Optional Pairing Commands** – Add extra rules or fun challenges to the draw.
- **Dropout Recovery** – Regenerate assignments when a participant drops out while preserving valid existing assignments where possible.
- **Input Validation** – Handle duplicate names, invalid participants, and impossible assignment combinations.

## 🛠️ Tech Stack

- **Python** – Core application logic
- **Streamlit** – Interactive web interface
- **Pytest** – Automated testing

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SaiMadhavReddy-C/secret-santa-sorted.git
cd secret-santa-sorted
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## 🧪 Run Tests

Run the automated test suite:

```bash
PYTHONPATH=. python -m pytest -q
```

The tests cover assignment generation, exclusion rules, invalid inputs, impossible combinations, and dropout recovery.

## 📁 Project Structure

```text
secret-santa-sorted/
│
├── app.py              # Streamlit application and interface
├── santa_engine.py     # Secret Santa assignment logic
├── santa_agent.py      # Agent-related module
├── requirements.txt    # Python dependencies
├── tests/
│   └── test_engine.py  # Automated engine tests
├── data/
│   └── .gitkeep
├── README.md
└── .gitignore
```

## 🎁 How It Works

1. Create a Secret Santa group.
2. Set the group name and gift budget.
3. Add participants to the roster.
4. Configure exclusions and optional challenges.
5. Generate the Secret Santa draw.
6. Let participants reveal their assigned recipients one at a time.

**Note:** The interactive reveal is designed for a shared device. Participants should take turns and avoid viewing one another's revealed cards.

## 🔒 Privacy Note

This project is designed as a lightweight group-based Secret Santa application. The current shared-device reveal flow is not a substitute for individual authenticated accounts or private delivery of assignments.

## 👨‍💻 Author

**Sai Madhav Reddy Challa**

GitHub: [@SaiMadhavReddy-C](https://github.com/SaiMadhavReddy-C)

---

*Built to make Secret Santa planning easier, fairer, and more fun. 🎄*

