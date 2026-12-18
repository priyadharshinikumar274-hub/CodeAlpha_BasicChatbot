"""CodeAlpha Task 4: Basic Rule-Based Chatbot.

A simple conversational chatbot built with Python 3 standard library
constructs (functions, loops, input/output, and rule-based matching).
"""

import re
from typing import Callable, List, Tuple

EXIT_PHRASES = {"bye", "goodbye", "exit", "quit", "see you"}

# Ordered list of (keywords, response) rules checked after normalization.
INTENT_RULES: List[Tuple[Tuple[str, ...], str]] = [
    (
        ("hello", "hi", "hey", "good morning", "good afternoon", "good evening"),
        "Hi!",
    ),
    (
        ("how are you", "how are u", "how do you do", "whats up", "what is up"),
        "I'm fine, thanks! How can I help you today?",
    ),
    (
        ("your name", "who are you", "what are you"),
        "I'm a Basic Rule-Based Chatbot built for CodeAlpha Task 4.",
    ),
    (
        ("help", "commands", "what can you do"),
        (
            "You can say things like 'hello', 'how are you', 'what is your name', "
            "'thanks', or 'bye' to exit."
        ),
    ),
    (
        ("thank you", "thanks", "thx"),
        "You're welcome! Let me know if you need anything else.",
    ),
]


def normalize_message(message: str) -> str:
    """Normalize user input for consistent rule matching."""
    cleaned = message.strip().lower()
    cleaned = re.sub(r"[^\w\s]", "", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def _matches_phrase(normalized: str, phrase: str) -> bool:
    """Return True if phrase appears in normalized as whole words."""
    pattern = rf"(?:^|\s){re.escape(phrase)}(?:$|\s)"
    return re.search(pattern, normalized) is not None


def get_bot_response(user_message: str) -> Tuple[str, bool]:
    """Return (reply, should_exit) for the given user_message."""
    if not isinstance(user_message, str):
        raise TypeError("user_message must be a string.")

    normalized = normalize_message(user_message)
    if not normalized:
        return "Please type a message so we can chat (or type 'bye' to exit).", False

    if any(_matches_phrase(normalized, phrase) for phrase in EXIT_PHRASES):
        return "Goodbye! Have a great day!", True

    for keywords, response in INTENT_RULES:
        if any(_matches_phrase(normalized, keyword) for keyword in keywords):
            return response, False

    return (
        "I'm not sure how to respond to that yet. Type 'help' to see what I understand, "
        "or 'bye' to exit."
    ), False


def run_chatbot(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Run an interactive chatbot loop until the user exits."""
    output_fn("Basic Chatbot is ready! Type 'help' for options or 'bye' to exit.")

    while True:
        try:
            user_input = input_fn("You: ")
        except (EOFError, KeyboardInterrupt):
            output_fn("\nBot: Goodbye! Have a great day!")
            break

        reply, should_exit = get_bot_response(user_input)
        output_fn(f"Bot: {reply}")
        if should_exit:
            break


if __name__ == "__main__":
    run_chatbot()
