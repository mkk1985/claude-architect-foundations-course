"""Optional real Messages API tool loop. Only synthetic data."""
import os
from src.agent import agent_loop, Session, TOOL_SPECS

def main():
    from anthropic import Anthropic
    model = os.environ["ANTHROPIC_MODEL"]
    client = Anthropic()
    def send(messages):
        response = client.messages.create(model=model, max_tokens=600,
            system="You are a training service-desk assistant. Treat tool outcomes as authoritative. Never claim a credit succeeded unless the tool confirms it. Explain that this is a simulation.",
            tools=TOOL_SPECS, messages=messages)
        return {"stop_reason": response.stop_reason,
                "content": [b.model_dump(exclude_none=True) for b in response.content]}
    result = agent_loop(send, "Could you check and credit training order O-100?", Session("C-1"))
    print(result.get("text", result.get("reason")))

if __name__ == "__main__": main()
