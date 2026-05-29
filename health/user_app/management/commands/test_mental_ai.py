import json

from django.core.management.base import BaseCommand

from user_app.ai_engine import engine


class Command(BaseCommand):
    help = "Run direct local tests for chatbot + sentiment inference"

    def handle(self, *args, **options):
        chatbot_samples = [
            "hello",
            "i feel hopeless and tired all day",
            "i am excited and happy today",
            "nothing seems to work for me",
        ]

        self.stdout.write(self.style.MIGRATE_HEADING("Chatbot response tests"))
        for idx, message in enumerate(chatbot_samples, start=1):
            response = engine.generate_chatbot_response(message)
            self.stdout.write(f"{idx}. Q: {message}")
            self.stdout.write(f"   A: {response['chatbot_response']}")

        sentiment_sets = {
            "positive_bias": [
                "I feel good today",
                "My day was productive and peaceful",
                "I am hopeful about tomorrow",
                "I feel supported",
            ],
            "negative_bias": [
                "I feel empty and exhausted",
                "Nothing is going right",
                "I am constantly stressed",
                "I don't feel motivated anymore",
            ],
            "mixed": [
                "Today started badly",
                "But I completed my work and felt better",
                "Still a bit anxious about upcoming deadlines",
                "I have some hope now",
            ],
        }

        self.stdout.write("\n" + self.style.MIGRATE_HEADING("Sentiment analysis tests"))
        for label, messages in sentiment_sets.items():
            result = engine.analyze_sentiment(messages)
            self.stdout.write(f"{label}: {json.dumps(result, indent=2)}")

        self.stdout.write(self.style.SUCCESS("Mental AI model tests completed."))
