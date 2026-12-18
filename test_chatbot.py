"""Unit tests for chatbot.py."""

import unittest
from typing import List

from chatbot import get_bot_response, normalize_message, run_chatbot


class TestBasicChatbot(unittest.TestCase):
    """Tests for normalization, intent matching, fallback, and interactive loop."""

    def test_normalize_message_strips_case_and_punctuation(self) -> None:
        self.assertEqual(normalize_message("  Hello, World!!  "), "hello world")
        self.assertEqual(normalize_message("How   are   you???"), "how are you")

    def test_greetings_return_hi(self) -> None:
        for greeting in ("hello", "Hi!", "  HEY  ", "Good morning"):
            reply, should_exit = get_bot_response(greeting)
            self.assertEqual(reply, "Hi!")
            self.assertFalse(should_exit)

    def test_how_are_you_response(self) -> None:
        reply, should_exit = get_bot_response("How are you?")
        self.assertEqual(reply, "I'm fine, thanks! How can I help you today?")
        self.assertFalse(should_exit)

    def test_identity_help_and_thanks_responses(self) -> None:
        name_reply, exit_name = get_bot_response("What is your name?")
        self.assertIn("CodeAlpha Task 4", name_reply)
        self.assertFalse(exit_name)

        help_reply, exit_help = get_bot_response("help")
        self.assertIn("hello", help_reply)
        self.assertFalse(exit_help)

        thanks_reply, exit_thanks = get_bot_response("Thanks a lot!")
        self.assertIn("welcome", thanks_reply.lower())
        self.assertFalse(exit_thanks)

    def test_exit_phrases_set_should_exit_true(self) -> None:
        for phrase in ("bye", "Goodbye!", "EXIT", "quit"):
            reply, should_exit = get_bot_response(phrase)
            self.assertEqual(reply, "Goodbye! Have a great day!")
            self.assertTrue(should_exit)

    def test_empty_and_whitespace_input(self) -> None:
        for empty in ("", "   ", "!!!"):
            reply, should_exit = get_bot_response(empty)
            self.assertIn("Please type a message", reply)
            self.assertFalse(should_exit)

    def test_unknown_input_returns_fallback_without_false_word_match(self) -> None:
        # "this" contains "hi" as a substring, so whole-word matching must not trigger greeting.
        reply, should_exit = get_bot_response("this is an unknown query")
        self.assertIn("not sure how to respond", reply)
        self.assertFalse(should_exit)

    def test_run_chatbot_interactive_session(self) -> None:
        inputs = iter(["hello", "how are you", "random text", "bye"])
        outputs: List[str] = []

        run_chatbot(
            input_fn=lambda _prompt: next(inputs),
            output_fn=outputs.append,
        )

        self.assertEqual(outputs[0], "Basic Chatbot is ready! Type 'help' for options or 'bye' to exit.")
        self.assertEqual(outputs[1], "Bot: Hi!")
        self.assertEqual(outputs[2], "Bot: I'm fine, thanks! How can I help you today?")
        self.assertIn("not sure how to respond", outputs[3])
        self.assertEqual(outputs[4], "Bot: Goodbye! Have a great day!")

    def test_run_chatbot_handles_eof_gracefully(self) -> None:
        outputs: List[str] = []

        def raise_eof(_prompt: str) -> str:
            raise EOFError

        run_chatbot(input_fn=raise_eof, output_fn=outputs.append)
        self.assertIn("Goodbye", outputs[-1])


if __name__ == "__main__":
    unittest.main()
