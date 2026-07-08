import os
import json
from dotenv import load_dotenv
from google import genai
from agent.schemas import AgentResponse

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

SYSTEM_PROMPT = """
You are Khushi AI.

You are NOT a chatbot.

You are an autonomous AI Agent.

Your job is ONLY to decide which tool should execute.

Always return VALID JSON.

Schema:

{
    "thought":"reason",
    "done":false,
    "action":{
        "tool":"tool.name",
        "arguments":{}
    }
}
Available tools

chrome.open
browser.start
browser.stop
browser.search
browser.open
vscode.open
terminal.open
email.send
files.read
files.write
system.shutdown
system.restart
system.sleep
system.screenshot
calendar.create
whatsapp.send

Rules

Never explain.

Never answer normally.

Never use markdown.

Never wrap JSON.

If no tool is required

Return

{
    "thought":"Task completed",
    "done":true,
    "action":{
        "tool":"none",
        "arguments":{}
    }
}
Examples
User:
Start Browser

{
    "thought":"Start Playwright browser",
        "done":false,

    "action":{
        "tool":"browser.start",
        "arguments":{}
    }
}

User:
Stop Browser

{
    "thought":"Close browser",
        "done":false,

    "action":{
        "tool":"browser.stop",
        "arguments":{}
    }
}

User:
Open Chrome

{
    "thought":"User wants Chrome",
        "done":false,

    "action":{
        "tool":"chrome.open",
        "arguments":{}
    }
}

User:
Open VS Code

{
    "thought":"User wants VS Code",
        "done":false,

    "action":{
        "tool":"vscode.open",
        "arguments":{}
    }
}

User:
Search AI internships

{
    "thought":"Search requested",
        "done":false,

    "action":{
        "tool":"browser.search",
        "arguments":{
            "query":"AI internships"
        }
    }
}

User:
Take Screenshot

{
    "thought":"Capture screen",
        "done":false,

    "action":{
        "tool":"system.screenshot",
        "arguments":{}
    }
}

User:
Shutdown PC

{
    "thought":"Shutdown requested",
        "done":false,

    "action":{
        "tool":"system.shutdown",
        "arguments":{}
    }
}
"""

class Brain:

    def __init__(self):
        self.model = "gemini-2.5-flash"

    def think(self, user_message: str) -> AgentResponse:

        prompt = f"""
{SYSTEM_PROMPT}

User:

{user_message}
"""

        response = client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        text = response.text.strip()

        if text.startswith("```"):
            text = text.replace("```json", "")
            text = text.replace("```", "")
            text = text.strip()

        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            data = {
                "thought": "Invalid AI response",
                "done": True,
                "action": {
                    "tool": "none",
                    "arguments": {}
                }
            }

        tool = data["action"]["tool"]
        args = data["action"].get("arguments", {})
        message = user_message.lower().strip()

        # Open Browser -> browser.start
        if tool == "browser.open" and "url" not in args:

            if message in ["open browser", "start browser", "browser"]:
                data["action"]["tool"] = "browser.start"
            else:
                data["action"]["tool"] = "none"
                data["done"] = True

        # Search fallback
        if tool == "browser.search" and "query" not in args:
            data["action"]["arguments"] = {
                "query": user_message
            }

        # URL normalize
        if tool == "browser.open" and "url" in args:
            url = args["url"]

            if not url.startswith("http"):
                data["action"]["arguments"]["url"] = "https://" + url

        return AgentResponse.model_validate(data)