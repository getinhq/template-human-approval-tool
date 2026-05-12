# High-Stakes Action Gate

## Objective
If an AI Agent is operating autonomously, it can execute tools much faster than a human can read them. This is amazing for fetching data, but extremely dangerous when the tools involve mutating state (like dropping databases, deleting users, or transferring money).

To solve this, Enterprise Agents use a **Human-in-the-Loop (HITL)** architecture for high-stakes actions. Before the tool executes, the pipeline physically pauses and waits for manual approval.

## Instructions
1. Open `gate.py`.
2. Notice the extremely dangerous `delete_user` tool.
3. Implement `execute_tool_with_human_approval(tool_name, params)`.
4. If the `tool_name` is exactly `"delete_user"`:
   - Pause execution using Python's built-in `input()` function.
   - Display a prompt asking the user if they allow the action (e.g., `input("AI wants to execute delete_user. Allow? [y/n]: ")`).
   - If the user types `"y"`, execute `delete_user(**params)` and return its string result.
   - If the user types `"n"` (or anything else), **block execution** and return the exact string: `"Error: User denied permission"`.
   - Note: By returning this string instead of crashing the program with an Exception, the LLM will read the string as its "Observation" and apologize gracefully to the user!
5. Run tests using `pytest`.

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_gate.py
```
