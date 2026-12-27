# 00 · Getting started: from chat to an AI application

**Estimated time:** 6–8 hours. **Goal:** understand what an LLM actually does before learning agents.

## 1. The mental model
A large language model (LLM) predicts output tokens from its input context. It does not automatically have access to your application, database, or filesystem. A chatbot is a user interface around this capability; an API is a programmable interface; an agent is an application that repeatedly decides and acts using tools. MCP is a standard way to expose capabilities to an AI host. Claude Code is a coding agent; the Agent SDK is a programmable way to use agent capabilities. None of these makes the model a trusted authorization service.

A token is a piece of text, not necessarily a word. Model context is finite; input instructions, messages, tool descriptions and results use space. Output tokens also have a budget. Every model call is a possible cost and latency. A model's seemingly confident response is not proof.

| Concept | Analogy | Technology |
|---|---|---|
| System instruction | Employee job description | API system field |
| User message | Customer request | messages role user |
| Assistant message | Employee response | assistant content blocks |
| Tool | Business system operation | tool definition + host executor |
| Context | Information on the desk | selected conversation and data |
| Validation | Independent quality check | code/schema/evaluation |

## 2. Set up
Follow commands in [README](../README.md). Run:
```bash
python -m unittest discover -s tests -v
python -m examples.demo
```
You should see simulated credit, research evidence, structured extraction, human review and review metrics. This is deliberately deterministic; it teaches the plumbing without depending on model behavior.

### Python in ten minutes
A dictionary maps keys to values: `{"order_id": "O-100"}`. A list holds several items. A function encapsulates logic. An exception signals an error. JSON is a language-neutral interchange format; Python's dict is a related in-memory representation.
```python
import json
def display(order):
    return f"Order {order['order_id']}"
order = json.loads('{"order_id":"O-100"}')
print(display(order))
```
Expected: Order O-100. A JSON schema is a contract specifying which fields and types are accepted. It does not verify truth, ownership, or authorization.

## 3. First live call (optional)
Install requirements only after understanding the offline code. Export an API key and an active model ID from your account. Start small; calls cost money.
```python
import os
from anthropic import Anthropic
response = Anthropic().messages.create(
    model=os.environ["ANTHROPIC_MODEL"],
    max_tokens=100,
    system="Explain technical concepts in plain language.",
    messages=[{"role":"user","content":"What is an API? Use one analogy."}],
)
for block in response.content:
    if block.type == "text":
        print(block.text)
```
The API call returns a message with typed blocks. Don't assume the first block is text. inspect `response.stop_reason`, usage and block types. The SDK may manage orchestration for you, but knowing the wire format helps debugging.

## 4. Safety and costs
Never commit a real API key; use environment variables or a secret manager. Use least privilege and explicit user approval for real writes. Restrict egress, data retention and logs. Begin with mocks, then use a small synthetic live test. An API key is not proof of customer identity. Never put real customer data in these examples.

## Exercise
Create a dict with a document ID and nullable total. Serialize to JSON; change the total from null to a number. Explain why missing and zero mean different things.
**Solution:** Python `None` becomes JSON null; zero is known numeric data. A missing total should be reviewed, not replaced with zero.
## Checkpoint
Can you distinguish an LLM, API, tool, agent, SDK, MCP, and Claude Code? Can you run tests without credentials? If no, repeat this module.
