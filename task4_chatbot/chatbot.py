import json
import re
from pathlib import Path

FOLDER = Path(__file__).parent
FAQ_FILE = FOLDER / "faqs.json"
UNKNOWN_FILE = FOLDER / "unknown_questions.txt"
LIMIT = 0.4

COMMON = {"a", "an", "the", "is", "are", "i", "my", "do", "you", "your",
          "of", "to", "what", "when", "how", "will", "can", "in", "any",
          "there", "should", "be", "many"}


def load_faqs():
    try:
        with open(FAQ_FILE, encoding="utf-8-sig") as file:
            return json.load(file)["faqs"]
    except FileNotFoundError:
        print("faqs.json is missing. Put it next to chatbot.py.")
    except (json.JSONDecodeError, KeyError):
        print("faqs.json is not written correctly. Check commas and brackets.")
    raise SystemExit


def useful_words(text):
    found = re.findall(r"[a-z0-9]+", text.lower())
    return set(found) - COMMON


def score(user_text, saved_question):
    user = useful_words(user_text)
    if not user:
        return 0
    return len(user & useful_words(saved_question)) / len(user)


def save_unknown(text):
    with open(UNKNOWN_FILE, "a", encoding="utf-8") as file:
        file.write(text + "\n")


def reply(text, faqs):
    if text.lower() in {"hi", "hello", "hey"}:
        return "Hello! Ask me about the internship, or type help."
    if text.lower() == "help":
        return "\n".join(faq["question"] for faq in faqs)
    best = max(faqs, key=lambda faq: score(text, faq["question"]))
    if score(text, best["question"]) >= LIMIT:
        return best["answer"]
    save_unknown(text)
    return "Sorry, I do not know that. Type help to see the topics."


def main():
    faqs = load_faqs()
    print("Assistant ready. Type help for topics or bye to exit.")
    while True:
        text = input("You: ").strip()
        if not text:
            print("Bot: Please type a question.")
            continue
        if text.lower() in {"bye", "exit", "quit"}:
            print("Bot: Goodbye!")
            break
        print("Bot:", reply(text, faqs))


main()