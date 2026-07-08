from typing import Any, Dict, Literal
from pydantic import BaseModel, Field


ToolName = Literal[
    "chrome.open",
    "browser.start",
    "browser.stop",
    "browser.open",
    "browser.search",
    "browser.click",
    "browser.type",
    "browser.press",
    "browser.scroll",
    "browser.wait",
    "browser.dom",
    "vscode.open",
    "terminal.open",
    "email.send",
    "files.read",
    "files.write",
    "system.shutdown",
    "system.restart",
    "system.sleep",
    "system.screenshot",
    "calendar.create",
    "whatsapp.send",
    "none",
]


class ToolCall(BaseModel):
    tool: ToolName
    arguments: Dict[str, Any] = Field(default_factory=dict)


class AgentResponse(BaseModel):
    thought: str
    done: bool = False
    action: ToolCall