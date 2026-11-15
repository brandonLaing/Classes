---
tags: [CS431, operating-systems, assembly, x86-64, registers, calling-convention, stack, MOC]
topic: x86-64 Assembly
type: moc
course: CS431
---

# x86-64 Assembly — Map of Contents

## Core Concepts
- [[x86-64 Assembly#The Machine Model|Machine Model (Registers, Memory, Flags)]]
- [[x86-64 Assembly#General-Purpose Register Conventions|Register Conventions Table]]
- [[x86-64 Assembly#One Register Four Names|Register Width Names (rax/eax/ax/al)]]
- [[x86-64 Assembly#AT&T vs Intel Syntax|AT&T vs Intel Syntax]]
- [[x86-64 Assembly#The Three Operand Types|Operand Types & Memory Addressing]]
- [[x86-64 Assembly#Key Instructions|Key Instructions (mov, add, lea, cmp, jmp, push/pop, call/ret)]]
- [[x86-64 Assembly#The Stack|The Stack — Layout & Instructions]]
- [[x86-64 Assembly#System V Calling Convention (Linux macOS BSD)|System V Calling Convention]]
- [[x86-64 Assembly#Function Prologue and Epilogue|Prologue & Epilogue Pattern]]
- [[x86-64 Assembly#System Calls on x86-64 Linux|Syscall Interface]]

---

## Why Assembly for OS?

| OS Mechanism | Assembly Detail |
|---|---|
| Context switch | Save/restore all 16 GPRs |
| System call | Single `syscall` instruction crosses kernel boundary |
| Memory protection | Privilege check at instruction level |
| Buffer overflow | Return address on stack — stack layout matters |

---

## Register Quick Reference

| Register | Role | Saved By |
|----------|------|----------|
| `%rax` | Return value; syscall # | Caller |
| `%rdi/%rsi/%rdx/%rcx/%r8/%r9` | Args 1–6 | Caller |
| `%rsp` | Stack pointer | Callee |
| `%rbp` | Frame pointer | Callee |
| `%rbx, %r12–%r15` | Callee-saved scratch | Callee |
| `%r10, %r11` | Caller-saved scratch | Caller |

---

## Register Width Names

| 64-bit | 32-bit | 16-bit | 8-bit (low) |
|--------|--------|--------|-------------|
| `%rax` | `%eax` | `%ax` | `%al` |
| `%rbx` | `%ebx` | `%bx` | `%bl` |
| `%r8` | `%r8d` | `%r8w` | `%r8b` |

**32-bit write → clears upper 32 bits. 8/16-bit write → does NOT.**

---

## AT&T Syntax at a Glance

```
movq  %rax, %rbx   # src → dst  (AT&T order)
addq  $5, %rcx     # rcx = rcx + 5
movl  -4(%rbp), %eax  # eax = *(rbp - 4)
```

- `%reg` prefix — all registers
- `$val` prefix — all immediates
- Size suffix: `q`=8B, `l`=4B, `w`=2B, `b`=1B

---

## Operand Types

| Type | Syntax | What it means |
|------|--------|---------------|
| Immediate | `$42` | Literal 42 |
| Register | `%rax` | Value in rax |
| Memory | `(%rax)` | Value at address in rax |
| Memory+disp | `8(%rbp)` | Value at rbp+8 |
| Full form | `disp(%base, %idx, scale)` | base + idx×scale + disp |

---

## Key Instructions Summary

| Category | Instructions |
|----------|-------------|
| Move | `movq`, `movl`, `movzx`, `movsx` |
| Arithmetic | `addq`, `subq`, `imulq` |
| Bitwise | `andq`, `orq`, `xorq`, `shlq`, `shrq`, `sarq` |
| Address | `leaq` (no memory read — copies address) |
| Compare | `cmpq` (dst−src, sets flags), `testq` (dst&src, sets flags) |
| Jump | `jmp`, `je`, `jne`, `jl`, `jg`, `jle`, `jge` |
| Stack | `pushq`, `popq` |
| Control | `call`, `ret`, `leave` |
| Kernel | `syscall` |

### `lea` vs `mov`

```asm
movq (%rax), %rbx   # rbx = *rax  (memory read)
leaq (%rax), %rbx   # rbx = rax   (address copy, no read)
leaq (%rax,%rax,4), %rbx  # rbx = rax*5  (fast multiply)
```

---

## Flags & Conditional Jumps

| Flag | Set when |
|------|----------|
| ZF | result = 0 |
| SF | result negative |
| CF | unsigned overflow |
| OF | signed overflow |

| Jump | Condition |
|------|-----------|
| `je/jz` | ZF=1 |
| `jne/jnz` | ZF=0 |
| `jl` | SF≠OF (signed <) |
| `jg` | ZF=0 and SF=OF (signed >) |
| `jle` | ZF=1 or SF≠OF |
| `jge` | SF=OF |

---

## Stack Layout

```
High addr  ┌──────────────────┐
           │  caller's frame  │
           ├──────────────────┤ ← %rbp
           │  saved %rbp      │
           │  local variables │
           │  saved registers │
           ├──────────────────┤ ← %rsp  (top of stack)
Low addr   │   (free)         │
```

| Instruction | Effect |
|-------------|--------|
| `pushq src` | rsp -= 8; mem[rsp] = src |
| `popq dst` | dst = mem[rsp]; rsp += 8 |
| `call label` | push rip; jmp label |
| `ret` | pop rip |
| `leave` | mov rbp,rsp; pop rbp |

---

## System V Calling Convention

```
Arguments:    rdi  rsi  rdx  rcx  r8   r9   (then stack, right-to-left)
Return:       rax  (rdx for 2nd return value)
Alignment:    rsp must be 16-byte aligned before call
Red zone:     128 bytes below rsp reserved for current frame
```

### Callee-Saved (must be preserved by the function)

`%rbx`, `%rbp`, `%rsp`, `%r12`, `%r13`, `%r14`, `%r15`

### Caller-Saved (function may clobber freely)

`%rax`, `%rcx`, `%rdx`, `%rsi`, `%rdi`, `%r8`, `%r9`, `%r10`, `%r11`

---

## Prologue / Epilogue

```asm
# Prologue
pushq  %rbp
movq   %rsp, %rbp
subq   $N, %rsp       # N bytes for locals; keep rsp 16-byte aligned

# Epilogue
leave                  # = movq %rbp,%rsp; popq %rbp
ret
```

---

## Syscall Interface

| Register | Role |
|----------|------|
| `%rax` | Syscall number |
| `%rdi` | Arg 1 |
| `%rsi` | Arg 2 |
| `%rdx` | Arg 3 |
| `%r10` | Arg 4 (NOT %rcx — clobbered by syscall) |
| `%r8` | Arg 5 |
| `%r9` | Arg 6 |
| `%rax` (return) | Result (negative = errno) |

```asm
# write(1, buf, 6)
movq $1, %rax
movq $1, %rdi
leaq buf(%rip), %rsi
movq $6, %rdx
syscall
```

---

## Related Topics

| Topic | Link |
|-------|------|
| Introduction to OS | [[Introduction]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
| Memory Management | [[Memory Management]] |
