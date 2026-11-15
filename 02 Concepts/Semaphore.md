---
type: concept
courses: [CS431]
aliases: ["Semaphores", "P and V", "Binary Semaphore", "Counting Semaphore"]
tags: [operating-systems, concurrency]
---
# Semaphore

**In one sentence:** An integer synchronization variable with two atomic operations — **P** (wait) and **V** (signal) — that blocks processes instead of busy-waiting.

```
P(s): if s > 0 then s = s − 1  else block
V(s): if someone waits then wake one  else s = s + 1
```

| Kind | Values | Use |
|---|---|---|
| **Binary** (mutex) | 0/1 | Mutual exclusion on a [[Critical Section]] |
| **Counting** | 0..n | Count available resources (bounded-buffer slots) |

## Weakness
Easy to misuse — a swapped or missing P/V causes deadlock or broken exclusion → motivates [[Monitor|monitors]].

## Cross-class
DB locks in [[Two-Phase Locking]] are binary semaphores on data items.

## Related
- [[Concurrency#Semaphores|Concurrency]] · [[Concurrency#Solving Bounded-Buffer with Semaphores|bounded buffer]]
