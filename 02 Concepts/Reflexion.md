---
tags: [application, architecture]
type: concept
courses: [CS490]
---
# Reflexion

Reflexion is an [[AI Agent|agent]] framework that enables an agent to learn from its mistakes across episodes through verbal self-reflection. Proposed by Shinn et al. (2023).

## The problem it solves

Standard agents (including [[ReAct]]) can fail on a task and then try again with no memory of what went wrong. Reflexion gives agents a structured mechanism to reflect, diagnose failure, and adjust strategy for the next attempt.

## How it works

After each episode (attempt at a task), a reflection module generates a verbal self-assessment:
1. **Did the task succeed?** — evaluate the final outcome
2. **What went wrong?** — diagnose specific failure points
3. **How to adjust?** — produce a concrete strategy for the next attempt

This reflection is stored in long-term memory and provided to the agent at the start of the next episode.

```
Episode 1: Attempt → Fail
Reflection: "I used the wrong search query. Next time, be more specific."
Episode 2: Attempt (with reflection in context) → Better result
```

## Benefits

- Long-horizon learning — improves across multiple attempts
- Handles tasks where a single pass isn't enough
- No gradient updates required — all learning is "in-weights" of the reflection, stored as text

## Trade-offs

- Adds token cost and latency per episode (meta-reasoning)
- Complex to implement correctly
- Reflection quality depends on the underlying model's self-assessment ability
- Memory grows with each episode

## Related

- [[AI Agent]]
- [[ReAct]]
- [[Foundation Model]]
