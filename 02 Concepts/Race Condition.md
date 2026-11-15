---
type: concept
courses: [CS431, CS470]
aliases: ["Race Conditions", "Lost Update"]
tags: [operating-systems, concurrency]
---
# Race Condition

**In one sentence:** A bug where two or more processes access shared data at the same time and the result depends on the unpredictable order they run in.

## Example
```
counter = 5
A: temp = counter (5)      B: temp = counter (5)
A: counter = temp + 1 (6)  B: counter = temp + 1 (6)   ← one update lost
```

## Fix
Make the read-modify-write a [[Critical Section]] with mutual exclusion ([[Semaphore]], lock, [[Monitor]]).

## How each class uses it
- **CS431** — [[Concurrency#Race Condition|Concurrency]]
- **CS470** — the **lost update** problem between transactions → [[Ch20 - Introduction to Transaction Processing#20.4 Why Concurrency Control is Needed|Ch20 §20.4]]

## Related
- [[Concurrency & Transactions]]
