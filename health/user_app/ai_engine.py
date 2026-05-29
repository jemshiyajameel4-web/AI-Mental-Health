from __future__ import annotations

import os
import pickle
import re
import hashlib
from pathlib import Path
from typing import Any

import numpy as np
import requests

# Keep inference on CPU to avoid runtime issues on hosts without CUDA setup.
os.environ.setdefault("CUDA_VISIBLE_DEVICES", "-1")
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")


class MentalAIEngine:
    """Gemini-based chat + local sentiment inference for mental-fitness tracking."""

    def __init__(self) -> None:
        self._sentiment_loaded = False
        self._keras = None
        self.fallback_response = (
            "I am here with you. It sounds like this is a lot to carry right now. "
            "Let us take one small step together: try a slow breath in for 4 seconds, hold 4, and exhale 6. "
            "If you want, tell me what feels heaviest at this moment."
        )
        self.fallback_openers = (
            "Thank you for sharing this with me.",
            "I am really glad you reached out.",
            "You are not alone in this.",
            "It makes sense that this feels hard right now.",
        )
        self.fallback_actions = (
            "Try one gentle reset: inhale for 4 seconds, hold 4, and exhale 6 for 5 rounds.",
            "For the next 2 minutes, place both feet on the floor and notice five things around you.",
            "Take a sip of water, relax your shoulders, and do 6 slow breaths with a longer exhale.",
            "Choose one tiny task for the next 10 minutes so your mind gets one clear step.",
        )
        self.fallback_questions = (
            "What feels most difficult at this moment?",
            "Would it help to focus on stress, sleep, anxiety, or motivation first?",
            "Do you want a short plan for the next hour?",
            "What happened today that felt the heaviest?",
        )
        self.crisis_fallback_response = (
            "I am really glad you shared this. You deserve immediate support right now. "
            "If you might hurt yourself or someone else, call emergency services now (911 in the U.S.) "
            "or contact 988 (Suicide & Crisis Lifeline). "
            "If you can, stay with a trusted person while help is on the way."
        )
        # Uses env var first; falls back to the provided key.
        self.gemini_api_key = os.environ.get(
            "GEMINI_API_KEY",
            "AIzaSyAPjETWUVmLWzc1uFtD2izuqgj17cyAW2s",
        )
        self.gemini_models = [
            "gemini-2.0-flash-lite",
            "gemini-2.0-flash",
            "gemini-2.0-flash-001",
            "gemini-2.5-flash",
            "gemini-2.5-pro",
        ]
        self.system_prompt_mental = (
            "You are Medilife Mental Support Assistant, a mental wellness support chatbot. "
            "Primary role: emotional support, grounding, and practical coping suggestions. "
            "Reply in 5 to 8 warm, supportive sentences (about 90 to 160 words). "
            "Use this style: 1) validate feeling, 2) reflect key concern, 3) suggest 2 to 3 practical coping steps, "
            "4) end with one gentle check-in question. "
            "If the user asks for happiness tips, give practical habits for gratitude, connection, movement, sleep, and purpose. "
            "Do not diagnose, label disorders, shame, or use cold generic replies. "
            "Do not claim to be a therapist. "
            "If there is self-harm or harm-to-others risk, prioritize urgent safety guidance and crisis resources."
        )
        self.system_prompt_general = (
            "You are Medilife Assistant. Answer any user question clearly and directly. "
            "When the user asks normal knowledge, productivity, study, coding, or daily-life questions, "
            "give a useful answer in plain language using about 70 to 140 words. "
            "If the question is ambiguous, make one reasonable assumption and answer, then ask a short clarifying question. "
            "If the user expresses emotional distress, switch to a warm supportive tone with practical coping steps. "
            "Do not invent critical facts; say when uncertain."
        )
        self.crisis_keywords = (
            "suicide",
            "kill myself",
            "end my life",
            "self harm",
            "hurt myself",
            "want to die",
            "die",
            "harm someone",
            "kill someone",
            "can't go on",
            "overdose",
        )
        self.intent_catalog: dict[str, dict[str, Any]] = {
            "greeting": {
                "keywords": ("hi", "hello", "hey", "greetings", "morning", "afternoon", "evening"),
                "reflection": "Thank you for reaching out.",
                "tips": (
                    "If you want, you can share how your day feels emotionally in one sentence.",
                ),
                "question": "How are you feeling right now, physically and emotionally?",
            },
            "identity": {
                "keywords": ("name", "who", "what", "assistant", "bot", "doctor"),
                "reflection": "I am Medilife Mental Support Assistant.",
                "tips": (
                    "I can support stress, anxiety, sleep, low mood, and daily coping plans.",
                ),
                "question": "What would you like support with today?",
            },
            "general_tips": {
                "keywords": (
                    "mental health",
                    "mental",
                    "mrntal",
                    "wellbeing",
                    "wellness",
                    "tips",
                    "improve",
                    "better",
                    "healthy mind",
                    "self care",
                ),
                "reflection": "It is a strong step that you are asking for mental health support.",
                "tips": (
                    "Keep a regular sleep and wake schedule, even on weekends.",
                    "Do 5 minutes of slow breathing or mindfulness once or twice daily.",
                    "Move your body for 15 to 20 minutes and stay hydrated.",
                ),
                "question": "Would you like a simple morning and evening routine I can tailor for you?",
            },
            "happiness": {
                "keywords": (
                    "happi",
                    "happy",
                    "happiness",
                    "happincess",
                    "joy",
                    "meaning",
                    "purpose",
                    "grateful",
                    "gratitude",
                    "positive",
                ),
                "reflection": "It is meaningful that you want to build more happiness in daily life.",
                "tips": (
                    "Start a nightly 3-line gratitude note: one person, one moment, and one small win from today.",
                    "Protect your base routine with steady sleep, hydration, and 15 to 20 minutes of movement.",
                    "Add one connection habit each day, like a short check-in message or a 10-minute call.",
                ),
                "question": "Would you like me to build a simple 7-day happiness plan for your schedule?",
            },
            "stress": {
                "keywords": ("stress", "stressed", "pressure", "overwhelm", "burnout", "tense", "load", "deadline"),
                "reflection": "It sounds like pressure is building up and draining your energy.",
                "tips": (
                    "Use a 2-minute reset now: inhale 4, hold 4, exhale 6 for 6 rounds.",
                    "Pick one priority for the next 20 minutes and pause other tasks.",
                    "Drink water and take a short 5 to 10 minute walk to release body tension.",
                ),
                "question": "Which part of your day feels most stressful right now?",
            },
            "anxiety": {
                "keywords": ("anxiety", "anxious", "panic", "worried", "worry", "fear", "nervous", "racing"),
                "reflection": "That sounds like anxiety is keeping your mind on high alert.",
                "tips": (
                    "Try grounding: 5 things you see, 4 you feel, 3 you hear, 2 you smell, 1 you taste.",
                    "Keep your exhale longer than your inhale for 3 minutes.",
                    "Write one worry you can act on today and one you can postpone.",
                ),
                "question": "Do your anxious feelings happen at a specific time or trigger?",
            },
            "sleep": {
                "keywords": ("sleep", "insomnia", "awake", "wakeup", "wake", "night", "bed", "tired", "fatigue"),
                "reflection": "Your sleep pattern may be amplifying emotional strain.",
                "tips": (
                    "Start a 30-minute wind-down without screens before bed.",
                    "Dim lights, take slow breaths, and avoid caffeine late in the day.",
                    "Keep a fixed wake-up time to reset your body clock.",
                ),
                "question": "Is falling asleep or staying asleep harder for you?",
            },
            "low_mood": {
                "keywords": ("sad", "down", "hopeless", "empty", "low", "cry", "worthless", "depressed", "alone"),
                "reflection": "I hear that you are carrying a heavy emotional load.",
                "tips": (
                    "Start very small: one shower, one meal, and one short walk today.",
                    "Message one trusted person with a simple check-in text.",
                    "Write one kind sentence to yourself, even if it feels difficult.",
                ),
                "question": "What feels heaviest for you at this moment?",
            },
            "motivation": {
                "keywords": ("motivation", "focus", "lazy", "procrast", "stuck", "unproductive", "cannot focus"),
                "reflection": "It sounds like your energy and focus are both running low.",
                "tips": (
                    "Use the 5-minute start rule: begin with the smallest possible action.",
                    "Work in one 20-minute focus block, then take a 5-minute break.",
                    "Set one realistic win for today instead of a long task list.",
                ),
                "question": "Which single task would feel most meaningful to finish today?",
            },
            "anger": {
                "keywords": ("angry", "anger", "irritated", "frustrated", "rage", "annoyed"),
                "reflection": "Your frustration sounds intense and exhausting.",
                "tips": (
                    "Pause and slow your breathing before responding to anyone.",
                    "Release body tension with a brisk walk or stretch for 5 minutes.",
                    "Use 'I feel... when... I need...' to express your need calmly.",
                ),
                "question": "What situation is triggering the strongest frustration?",
            },
        }

    def _looks_like_crisis(self, text: str) -> bool:
        lowered = (text or "").lower()
        return any(keyword in lowered for keyword in self.crisis_keywords)

    def _build_fallback(self, user_message: str) -> str:
        if self._looks_like_crisis(user_message):
            return self.crisis_fallback_response
        if not self._looks_like_mental_health_query(user_message):
            return self._local_general_response(user_message)
        return self._local_support_response(user_message)

    def _tokenize(self, text: str) -> list[str]:
        return re.findall(r"[a-z']+", (text or "").lower())

    def _deterministic_pick(self, options: tuple[str, ...], seed_text: str) -> str:
        if not options:
            return ""
        seed = seed_text or "default"
        digest = hashlib.sha256(seed.encode("utf-8")).hexdigest()
        idx = int(digest[:8], 16) % len(options)
        return options[idx]

    def _score_intents(self, user_message: str) -> list[tuple[str, float]]:
        text = (user_message or "").lower()
        tokens = self._tokenize(user_message)
        scores: dict[str, float] = {}

        for intent_name, intent_data in self.intent_catalog.items():
            score = 0.0
            for keyword in intent_data["keywords"]:
                keyword_text = str(keyword).lower()
                if " " in keyword_text:
                    if keyword_text in text:
                        score += 2.5
                else:
                    if len(keyword_text) <= 3:
                        matched = any(token == keyword_text for token in tokens)
                    else:
                        matched = any(token == keyword_text or token.startswith(keyword_text) for token in tokens)
                    if matched:
                        score += 1.2
            if score > 0:
                scores[intent_name] = score

        has_question = "?" in text or any(word in tokens for word in ("what", "how", "can", "could", "help"))
        if has_question and scores.get("identity", 0) > 0 and len(tokens) <= 10:
            scores["identity"] += 2.0
        if len(tokens) <= 4 and scores.get("greeting", 0) > 0:
            scores["greeting"] += 1.5

        ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
        return ranked

    def _looks_like_mental_health_query(self, user_message: str) -> bool:
        if self._looks_like_crisis(user_message):
            return True
        ranked = self._score_intents(user_message)
        if not ranked:
            return False
        top_intent, top_score = ranked[0]
        return top_intent not in ("greeting", "identity") and top_score >= 1.2

    def _local_general_response(self, user_message: str) -> str:
        text = (user_message or "").strip()
        tokens = self._tokenize(text)
        if not text:
            return "Ask me any question, and I will do my best to help with a clear answer."

        if any(word in tokens for word in ("hello", "hi", "hey")):
            return "Hi, I am here and can help with any question. What do you want to ask?"

        if "?" in text or (tokens and tokens[0] in ("what", "why", "how", "when", "where", "who", "can", "could")):
            return (
                f"You asked: \"{text}\". I can help with this, but I need a bit more detail to answer accurately. "
                "Share context like your goal, level, or example input, and I will give a direct step-by-step answer."
            )

        return (
            "I can respond to any question, including study, coding, health habits, work, and daily planning. "
            "Ask your question in one line and include context so I can give a precise answer."
        )

    def _local_support_response(self, user_message: str) -> str:
        ranked = self._score_intents(user_message)
        if not ranked:
            opener = self._deterministic_pick(self.fallback_openers, user_message + "_o")
            action = self._deterministic_pick(self.fallback_actions, user_message + "_a")
            question = self._deterministic_pick(self.fallback_questions, user_message + "_q")
            return f"{opener} {action} {question}"

        primary_intent = ranked[0][0]
        primary_data = self.intent_catalog[primary_intent]

        if primary_intent == "greeting" and len(ranked) == 1:
            return (
                "Hi, I am Medilife Mental Support Assistant. "
                "I am here to support your emotional well-being with practical, gentle guidance. "
                "If you want, share what feels difficult today and we can take one step at a time."
            )

        if primary_intent == "identity" and len(ranked) == 1:
            return (
                "I am Medilife Mental Support Assistant. "
                "I support stress, anxiety, sleep, low mood, and daily coping habits with practical suggestions. "
                "Tell me what you are facing, and I will guide you with clear next steps."
            )

        tip_one = primary_data["tips"][0]
        tip_two = primary_data["tips"][1] if len(primary_data["tips"]) > 1 else ""
        tip_three = primary_data["tips"][2] if len(primary_data["tips"]) > 2 else ""

        secondary_tip = ""
        if len(ranked) > 1 and ranked[1][0] not in ("greeting", "identity"):
            secondary_data = self.intent_catalog[ranked[1][0]]
            secondary_tip = secondary_data["tips"][0]

        message_parts = [
            self._deterministic_pick(self.fallback_openers, f"{primary_intent}_opener_{user_message}"),
            primary_data["reflection"],
            tip_one,
            tip_two,
            tip_three,
        ]
        if secondary_tip:
            message_parts.append(f"Also consider this: {secondary_tip}")
        message_parts.append(primary_data["question"])

        return self._ensure_complete_ending(" ".join(part for part in message_parts if part).strip())

    def _get_keras(self):
        if self._keras is not None:
            return self._keras
        try:  # Prefer tf_keras when available (works well with legacy .h5 artifacts).
            import tf_keras as keras  # type: ignore
        except ModuleNotFoundError:
            from tensorflow import keras  # type: ignore
        self._keras = keras
        return keras

    def _is_incomplete_or_low_quality(self, reply: str) -> bool:
        words = reply.split()
        if len(words) < 16:
            return True
        if reply.endswith((" to", " and", " or", " but", " because", " if", " when", " that")):
            return True
        if "  " in reply:
            return True
        return False

    def _ensure_complete_ending(self, reply: str) -> str:
        cleaned = reply.rstrip(" ,;:-")
        if not cleaned:
            return cleaned
        if cleaned[-1] not in ".!?":
            cleaned += "."
        return cleaned

    def _polish_reply(self, text: str, user_message: str = "") -> str:
        reply = " ".join(text.split()).strip()
        if not reply:
            return self._build_fallback(user_message)
        reply = self._ensure_complete_ending(reply)
        if self._is_incomplete_or_low_quality(reply):
            if len(reply.split()) >= 10 and not reply.endswith(
                (" to.", " and.", " or.", " but.", " because.", " if.", " when.", " that.")
            ):
                return reply
            return self._local_support_response(user_message)
        return self._ensure_complete_ending(reply)

    def _project_dir(self) -> Path:
        return Path(__file__).resolve().parents[1]

    def _load_sentiment_assets(self) -> None:
        if self._sentiment_loaded:
            return

        keras = self._get_keras()
        project_dir = self._project_dir()
        sentiment_dir = project_dir / "Sentimental_Analysis_API-main"

        self.sent_model = keras.models.load_model(
            sentiment_dir / "model.h5", compile=False
        )
        with open(sentiment_dir / "modelweights.pkl", "rb") as fp:
            weights = pickle.load(fp)
            self.sent_model.set_weights(weights)
        with open(sentiment_dir / "tokenizer.pickle", "rb") as fp:
            self.sent_tokenizer = pickle.load(fp)

        self._sentiment_loaded = True

    def _gemini_generate(self, user_message: str) -> str:
        if not self.gemini_api_key:
            return self._build_fallback(user_message)

        prompt_user_message = user_message
        if self._looks_like_crisis(user_message):
            prompt_user_message = (
                f"{user_message}\n\n"
                "Safety priority: respond with brief, calm crisis support and immediate help resources."
            )

        system_prompt = (
            self.system_prompt_mental
            if self._looks_like_mental_health_query(user_message)
            else self.system_prompt_general
        )

        generation_payload = {
            "system_instruction": {
                "parts": [{"text": system_prompt}],
            },
            "contents": [
                {
                    "role": "user",
                    "parts": [{"text": prompt_user_message}],
                }
            ],
            "generationConfig": {
                "temperature": 0.6,
                "topP": 0.9,
                "maxOutputTokens": 320,
            },
        }

        for model_name in self.gemini_models:
            url = (
                f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
                f"?key={self.gemini_api_key}"
            )
            try:
                response = requests.post(url, json=generation_payload, timeout=30)
                if response.status_code != 200:
                    continue
                data = response.json()
                candidates = data.get("candidates", [])
                if not candidates:
                    continue
                parts = candidates[0].get("content", {}).get("parts", [])
                text = " ".join(part.get("text", "").strip() for part in parts).strip()
                if text:
                    return self._polish_reply(text, user_message)
            except requests.RequestException:
                continue

        return self._build_fallback(user_message)

    def generate_chatbot_response(self, user_message: str) -> dict[str, str]:
        response = self._gemini_generate(user_message)
        return {"user_query": user_message, "chatbot_response": response}

    def analyze_sentiment(self, chats: list[str]) -> dict[str, Any]:
        self._load_sentiment_assets()
        keras = self._get_keras()
        max_len = 100

        sequences = self.sent_tokenizer.texts_to_sequences(chats)
        padded = keras.preprocessing.sequence.pad_sequences(sequences, maxlen=max_len)
        preds = self.sent_model.predict(np.array(padded), verbose=0)

        positive_count = 0
        negative_count = 0
        raw_scores: list[float] = []
        for pred in preds:
            score = float(pred[0])
            raw_scores.append(round(score, 4))
            if score > 0.5:
                positive_count += 1
            else:
                negative_count += 1

        laplace_used = False
        if positive_count <= 0 or negative_count <= 0:
            laplace_used = True
            adj_pos = positive_count + 1
            adj_neg = negative_count + 1
            total_score = round(adj_pos / (adj_pos + adj_neg), 2)
        else:
            total_score = round(positive_count / (positive_count + negative_count), 2)

        return {
            "total_score": total_score,
            "positive_score": positive_count,
            "negative_score": negative_count,
            "sentence_count": len(chats),
            "raw_sentence_scores": raw_scores,
            "laplace_used": laplace_used,
        }


engine = MentalAIEngine()
