"""
AI agent powered by the Claude Agent SDK.

Usage:
    python src/agent.py "Your prompt here"

Environment:
    ANTHROPIC_API_KEY  — required, set before running
"""

import sys
import anyio
from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage, SystemMessage


async def run_agent(prompt: str) -> None:
    options = ClaudeAgentOptions(
        allowed_tools=["Read", "Glob", "Grep", "Bash"],
        permission_mode="default",
        max_turns=20,
    )

    print(f"Running agent with prompt: {prompt!r}\n")

    async for message in query(prompt=prompt, options=options):
        if isinstance(message, SystemMessage) and message.subtype == "init":
            session_id = message.data.get("session_id", "")
            print(f"Session: {session_id}\n")
        elif isinstance(message, ResultMessage):
            print("Result:")
            print(message.result)
            print(f"\nStop reason: {message.stop_reason}")


def main() -> None:
    prompt = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Hello! What can you help me with?"
    anyio.run(run_agent, prompt)


if __name__ == "__main__":
    main()
