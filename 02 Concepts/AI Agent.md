---
tags: [application, architecture]
type: concept
courses: [CS490]
---
# AI Agent

An AI agent is a system that perceives its environment and takes actions to accomplish a task. In the context of LLMs, the foundation model serves as the agent's "brain" — it processes information, plans actions, and decides when a task is complete. Tools allow the agent to interact with the world beyond text generation.

## Components

| Component | Role |
|---|---|
| **LLM (brain)** | Reasoning, planning, decision-making |
| **Tools** | Perception and action (web search, code execution, SQL, APIs) |
| **Memory** | Short-term (context window) + long-term (external storage) |
| **Planning framework** | [[ReAct]], [[Reflexion]], or custom |

## Tool categories

| Category | Purpose | Examples |
|---|---|---|
| Knowledge Augmentation | Retrieve missing information | Web search, RAG, SQL |
| Capability Extension | Tasks beyond text generation | Code interpreter, DALL-E, OCR |
| Write Actions | Modify the environment | Send email, update DB, call API |

## Why agents require more powerful models

Errors **compound** across multi-step tasks — a mistake in step 3 corrupts all subsequent steps. Additionally, tool access means failures can have real-world consequences (sending emails, executing transactions). This demands high reliability at every step.

## Planning frameworks

- **Decoupled planning** — generate full plan, validate, then execute
- **[[ReAct]]** — interleave Thought → Action → Observation steps
- **[[Reflexion]]** — learn from failures across episodes via self-reflection

## Common failure modes

- Tool misuse (wrong tool or parameters)
- Incoherent action sequences
- False belief that task is complete (reflection failure)
- Inefficiency (too many steps)

## Related

- [[ReAct]]
- [[Reflexion]]
- [[Retrieval-Augmented Generation]]
- [[Foundation Model]]
- [[LLM-as-a-Judge]]
