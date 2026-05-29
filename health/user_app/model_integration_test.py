from dataclasses import dataclass

from user_app.ai_engine import engine


@dataclass
class MockQuestion:
    question_id: int
    option_a_score: int
    option_b_score: int
    option_c_score: int


def compute_questionnaire_score(questions, answer_map):
    total_score = 0
    max_score = 0
    for q in questions:
        selected = answer_map.get(f"question_{q.question_id}")
        if selected:
            total_score += int(getattr(q, f"{selected}_score", 0))
            max_score += 10
    pct = (total_score / max_score * 100) if max_score else 0
    return total_score, max_score, round(pct, 2)


def test_questionnaire_cases():
    questions = [
        MockQuestion(1, 8, 5, 1),
        MockQuestion(2, 9, 4, 2),
        MockQuestion(3, 10, 6, 3),
        MockQuestion(4, 7, 5, 2),
    ]

    scenarios = {
        "high_wellbeing": {
            "question_1": "option_a",
            "question_2": "option_a",
            "question_3": "option_a",
            "question_4": "option_a",
        },
        "moderate_wellbeing": {
            "question_1": "option_b",
            "question_2": "option_b",
            "question_3": "option_b",
            "question_4": "option_b",
        },
        "low_wellbeing": {
            "question_1": "option_c",
            "question_2": "option_c",
            "question_3": "option_c",
            "question_4": "option_c",
        },
    }

    print("\nQuestionnaire scoring checks:")
    for name, answers in scenarios.items():
        total, max_score, pct = compute_questionnaire_score(questions, answers)
        print(f"- {name}: total={total}, max={max_score}, percentage={pct}%")


def test_chatbot_and_emotion():
    print("\nChatbot response checks:")
    user_messages = [
        "hello",
        "i am feeling anxious and stressed",
        "i don't feel motivated",
    ]
    for msg in user_messages:
        reply = engine.generate_chatbot_response(msg)
        print(f"- Q: {msg}")
        print(f"  A: {reply['chatbot_response'][:140]}")

    print("\nSentiment checks:")
    samples = {
        "positive": [
            "I feel grateful",
            "I had a good day",
            "I am hopeful",
            "I feel calm",
        ],
        "negative": [
            "I feel empty",
            "I am very sad",
            "Nothing is working",
            "I feel hopeless",
        ],
        "mixed": [
            "Today was hard",
            "But I made progress",
            "I still feel worried",
            "I can do better tomorrow",
        ],
    }

    for name, chats in samples.items():
        result = engine.analyze_sentiment(chats)
        print(f"- {name}: {result}")


if __name__ == "__main__":
    test_questionnaire_cases()
    test_chatbot_and_emotion()
