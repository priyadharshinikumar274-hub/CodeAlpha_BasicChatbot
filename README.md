# CodeAlpha Task 4: Basic Chatbot

A simple, rule-based conversational chatbot written in Python 3 using functions, loops, input/output, and conditional intent matching.

## Features

- **Rule-Based Intent Matching**: Responds to greetings (`hello`, `hi`, `hey`), status questions (`how are you`), identity queries (`what is your name`), help requests (`help`), gratitude (`thanks`), and farewells (`bye`, `exit`, `quit`).
- **Whole-Word & Case-Insensitive Normalization**: Ignores extra whitespace, casing, and punctuation without false substring matches (e.g., `"this"` does not match `"hi"`).
- **Empty & Unknown Input Handling**: Prompts gently on blank input and provides a clear fallback suggestion for unrecognized messages.
- **Graceful Exit**: Exits cleanly on `bye`/`goodbye`/`exit`/`quit`, `EOFError`, or `KeyboardInterrupt`.

## Requirements

- Python 3.8+ (uses only Python standard library modules: `re`, `typing`)

## Project Structure

- `chatbot.py` — Main chatbot logic (`normalize_message`, `get_bot_response`, and `run_chatbot`)
- `test_chatbot.py` — Unit tests for all intents, edge cases, and interactive session flow
- `README.md` — Project documentation
- `.gitignore` — Git ignore rules for Python cache and environment files

## Usage

Run the chatbot interactively:

```bash
python chatbot.py
```

Example conversation:

```text
Basic Chatbot is ready! Type 'help' for options or 'bye' to exit.
You: hello
Bot: Hi!
You: how are you?
Bot: I'm fine, thanks! How can I help you today?
You: bye
Bot: Goodbye! Have a great day!
```

## Running Tests

```bash
python -m unittest -v test_chatbot.py
```
