import pytest
from gate import execute_tool_with_human_approval

def test_human_approval_granted(monkeypatch):
    # Mock sys.stdin via monkeypatch to simulate the human typing "y" into the CLI
    monkeypatch.setattr('builtins.input', lambda _: "y")
    
    result = execute_tool_with_human_approval("delete_user", {"user_id": 88})
    
    # Assert the tool actually ran because approval was granted
    assert result == "Success: User 88 has been permanently deleted."

def test_human_approval_denied(monkeypatch):
    # Mock sys.stdin to simulate the human typing "n"
    monkeypatch.setattr('builtins.input', lambda _: "n")
    
    result = execute_tool_with_human_approval("delete_user", {"user_id": 99})
    
    # Assert the tool was blocked and the specific error message was returned to the LLM
    assert result == "Error: User denied permission", "Must return the exact denial message so the LLM can see it"

def test_human_approval_default_deny(monkeypatch):
    # If the user types garbage instead of 'y', default to blocking the action
    monkeypatch.setattr('builtins.input', lambda _: "garbage_input")
    
    result = execute_tool_with_human_approval("delete_user", {"user_id": 100})
    
    assert result == "Error: User denied permission"
