---
type: concept
courses: [CS431]
aliases: ["System Calls", "Supervisor Call", "syscall"]
tags: [operating-systems, fundamentals]
---
# System Call

**In one sentence:** The interface through which a user program asks the kernel to perform a privileged operation on its behalf.

## Library call → system call → kernel
```
printf()  (library call, user mode)
   └─ write()  (system call wrapper)
         └─ trap / supervisor call → kernel mode → OS handler → return
```

- **Library call** — ordinary function in user space; may or may not make a system call.
- **System call / supervisor call** — crosses into [[Kernel Mode and User Mode|kernel mode]].

## Cross-class
In CS490, [[AI Agent|agents]] call **tools** through a similar narrow interface — the model can't touch the world directly; it asks a controlled layer to act for it.

## Related
- [[Introduction#Library Calls, System Calls, and Supervisor Calls|Introduction]] · [[Interrupt]]
