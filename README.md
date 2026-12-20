# 🎅 Secret Santa, Sorted

### Make Secret Santa simple, fun, and fair.

**The names are in. The mystery is on. Let the gifting begin!** 🎁

Secret Santa, Sorted is a Python-powered web app that makes organizing Secret Santa easier. Create your group, add participants, set pairing rules, generate fair assignments, and reveal recipients through an interactive card experience.

## ✨ Features

- 🎄 Group Creation and gift budgets
- 👥 Participant management
- 🚫 Custom pairing exclusions
- 🎯 Fair assignments with no self-pairings
- 🃏 Interactive card-by-card reveal
- 🎲 Special pairing rules and challenges
- 🔄 Participant dropout recovery
- 🛡️ Input validation

## 🤖 AI Co-Pilot

Powered by **Strands Agents** and **Groq** model inference.

- 🎁 Creative gift challenges
- 💡 Three budget-aware gift ideas
- 🎉 Group activities
- 📋 Organizer tips

*Gift prices are AI-generated estimates, not live retailer prices.*

**AWS integration:** Uses the AWS open-source Strands Agents framework locally. Groq provides model inference. No AWS cloud deployment or Amazon Bedrock integration is currently used.

## 🛠️ Built With

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web interface |
| Strands Agents | AI agent framework |
| Groq API | Model inference |
| Pytest | Automated testing |

## 🚀 Getting Started

Clone the repository:

    git clone https://github.com/SaiMadhavReddy-C/secret-santa-sorted.git
    cd secret-santa-sorted

Create a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Configure AI (optional):

    export GROQ_API_KEY="your_groq_api_key"

Never commit your API key.

Run the application:

    streamlit run app.py

Open http://localhost:8501

## 🧪 Run Tests

    PYTHONPATH=. python -m pytest -q

## 📁 Project Structure

    secret-santa-sorted/
    ├── app.py
    ├── santa_engine.py
    ├── santa_agent.py
    ├── requirements.txt
    ├── tests/
    ├── data/
    └── README.md

## 🎁 How It Works

1. Create your group.
2. Set the gift budget.
3. Add participants.
4. Configure exclusions and special rules.
5. Generate assignments.
6. Reveal recipients one by one.
7. Enjoy the gift exchange!

## 🔒 Privacy Note

The reveal experience is designed for a shared device. Individual authenticated accounts and private assignment delivery are not currently provided.

## 👨‍💻 Created By

**Sai Madhav Reddy Challa**

GitHub: [@SaiMadhavReddy-C](https://github.com/SaiMadhavReddy-C)

**Because the best gifts come with a little mystery.** 🎅🎄
