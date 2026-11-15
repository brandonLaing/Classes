---
tags: [application, architecture]
type: concept
courses: [CS490]
---
# ReAct

ReAct (Reasoning and Acting) is an [[AI Agent|agent]] framework that interleaves explicit reasoning steps (thoughts) with action steps, making the agent's decision process transparent and auditable. Proposed by Yao et al. (2022).

## The loop

```
Thought:     I need the capital of France.
Action:      Search["capital of France"]
Observation: Paris is the capital of France.
Thought:     I now have the answer.
Answer:      Paris
```

The cycle repeats: **Thought → Action → Observation → Thought → ...**

- **Thought** — the agent's internal reasoning about what to do next and why
- **Action** — a tool call (search, execute code, query DB, etc.)
- **Observation** — the result returned by the tool

## Why it works

Traditional chain-of-thought prompting reasons but can't act. ReAct connects reasoning with tool use — each observation updates the agent's understanding and guides the next reasoning step. This mirrors how humans think through problems: reason, try something, observe the result, adjust.

## Strengths

- **Transparency** — the reasoning trace is visible and debuggable
- **Adaptability** — observations can redirect the plan mid-task
- **Tool chaining** — naturally supports multi-tool workflows

## Limitations

- Each thought + action + observation adds tokens → increased cost and latency
- Debugging complex multi-step traces can still be difficult

## Related

- [[AI Agent]]
- [[Reflexion]]
- [[Retrieval-Augmented Generation]]
- [[Foundation Model]]
