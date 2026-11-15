---
tags: [CS431, operating-systems, assembly, x86-64, registers, calling-convention, stack]
topic: x86-64 Assembly
type: lecture
course: CS431
---

# x86-64 Assembly

## Why Assembly in an OS Course?

The OS touches hardware directly — understanding assembly is not optional when studying:

| OS Mechanism          | Why Assembly Matters                                                      |
| --------------------- | ------------------------------------------------------------------------- |
| **Context switch**    | Save and restore all 16 general-purpose registers                         |
| **System call**       | A single `syscall` instruction crosses the kernel boundary                |
| **Memory protection** | Privilege checks happen at the instruction level                          |
| **Buffer overflow**   | Return address lives on the stack — knowing the stack layout is essential |

> [!note]
> 

---

## The Machine Model

The CPU operates on three resources:

- **Registers** — 16 general-purpose registers (GPRs) + `rip` (instruction pointer) + flags
- **Memory** — a flat byte-addressable array; the stack lives here
- **Flags register** — a set of single-bit condition codes set by arithmetic/comparison instructions

```
Registers:  rax  rbx  rcx  rdx  rsi  rdi  rbp  rsp  r8–r15
              |
              └── subset: eax (32-bit), ax (16-bit), al/ah (8-bit)

Memory:  [ byte 0 | byte 1 | byte 2 | ... ]   ← rip points into this
```

> [!note]
> 

---

## General-Purpose Register Conventions

| Register | Role | Caller/Callee Saved |
|----------|------|---------------------|
| `%rax` | Return value; syscall number | Caller-saved |
| `%rdi` | Argument 1 | Caller-saved |
| `%rsi` | Argument 2 | Caller-saved |
| `%rdx` | Argument 3 | Caller-saved |
| `%rcx` | Argument 4 | Caller-saved |
| `%r8` | Argument 5 | Caller-saved |
| `%r9` | Argument 6 | Caller-saved |
| `%rsp` | Stack pointer (top of stack) | Callee-saved |
| `%rbp` | Frame pointer (base of current frame) | Callee-saved |
| `%rbx` | Scratch — callee must preserve | Callee-saved |
| `%r12` | Scratch — callee must preserve | Callee-saved |
| `%r13` | Scratch — callee must preserve | Callee-saved |
| `%r14` | Scratch — callee must preserve | Callee-saved |
| `%r15` | Scratch — callee must preserve | Callee-saved |
| `%r10` | Scratch — caller must preserve | Caller-saved |
| `%r11` | Scratch — caller must preserve | Caller-saved |

> [!note]
> 

> [!question]
> 

---

## One Register, Four Names

Every GPR can be accessed at four widths. **Writing the 32-bit name (`eax`) clears the upper 32 bits automatically; writing 8-bit or 16-bit names does NOT.**

```
64-bit:  %rax   ████████ ████████ ████████ ████████ ████████ ████████ ████████ ████████
32-bit:  %eax                                         ████████ ████████ ████████ ████████
16-bit:  %ax                                                              ████████ ████████
 8-bit:  %al                                                                        ████████
 8-bit:  %ah                                                               ████████
```

**Key rule:** `mov $1, %eax` zeroes bits 32–63. `mov $1, %ax` leaves bits 16–63 unchanged.

Same pattern for all registers: `rbx/ebx/bx/bl`, `rcx/ecx/cx/cl`, `r8/r8d/r8w/r8b`, etc.

> [!note]
> 

---

## AT&T vs Intel Syntax

This course uses **AT&T syntax** (used by GCC, GDB, and most Linux tooling).

| Feature | AT&T (used here) | Intel |
|---------|-----------------|-------|
| Operand order | `source, destination` | `destination, source` |
| Register prefix | `%rax` | `rax` |
| Immediate prefix | `$42` | `42` |
| Size suffix | `movq` (quad), `movl` (long), `movw` (word), `movb` (byte) | inferred from register |
| Memory dereference | `(%rax)` | `[rax]` |

```asm
# AT&T: copy rax into rbx
movq  %rax, %rbx

# Intel equivalent
mov   rbx, rax
```

> [!note]
> 

---

## The Three Operand Types

Every instruction operand is one of three kinds:

| Type | Syntax | Meaning | Example |
|------|--------|---------|---------|
| **Immediate** | `$value` | Literal constant | `$42`, `$0xFF` |
| **Register** | `%reg` | Contents of the register | `%rax`, `%r12` |
| **Memory** | `(%reg)` or `disp(%base, %index, scale)` | Value at that address | `(%rsp)`, `8(%rbp)` |

### Full Memory Operand Syntax

```
disp(base, index, scale)

address = disp + base + index × scale

disp   — constant byte offset (can be negative)
base   — any GPR
index  — any GPR except %rsp
scale  — 1, 2, 4, or 8

Examples:
  (%rsp)           → address = rsp
  8(%rbp)          → address = rbp + 8
  (%rbx, %rcx, 4) → address = rbx + rcx*4
  -4(%rbp)         → address = rbp - 4  (local variable access)
```

> [!note]
> 

---

## Key Instructions

### Data Movement

| Instruction | Operation | Notes |
|-------------|-----------|-------|
| `movq src, dst` | `dst ← src` | Copies 8 bytes |
| `movl src, dst` | `dst ← src` (32-bit) | Zeroes upper 32 bits of dst register |
| `movzx src, dst` | Zero-extend src into dst | `movzbl %al, %eax` |
| `movsx src, dst` | Sign-extend src into dst | `movsbq %al, %rax` |

### Arithmetic & Logic

| Instruction | Operation |
|-------------|-----------|
| `addq src, dst` | `dst ← dst + src` |
| `subq src, dst` | `dst ← dst - src` |
| `imulq src, dst` | `dst ← dst × src` (signed) |
| `andq src, dst` | `dst ← dst & src` (bitwise) |
| `orq src, dst` | `dst ← dst \| src` (bitwise) |
| `xorq src, dst` | `dst ← dst ^ src` (bitwise) |
| `shlq $n, dst` | `dst ← dst << n` (left shift) |
| `shrq $n, dst` | `dst ← dst >> n` (logical right shift) |
| `sarq $n, dst` | `dst ← dst >> n` (arithmetic right shift, sign-extends) |

### Address Calculation

| Instruction | Operation | Key Use |
|-------------|-----------|---------|
| `leaq addr, dst` | `dst ← address` (no memory access) | Pointer arithmetic; multiply by 2/3/4/5/8/9 |

**`lea` vs `mov` distinction:**

```asm
movq (%rax), %rbx   # rbx = *rax  (reads memory at address in rax)
leaq (%rax), %rbx   # rbx = rax   (copies the address itself — no memory read)

# Fast multiply trick: rbx = rax * 5
leaq (%rax, %rax, 4), %rbx   # rbx = rax + rax*4 = rax*5, no mul instruction needed
```

> [!note]
> 

> [!question]
> 

### Comparisons and Flags

| Instruction | Operation | Flags Set |
|-------------|-----------|-----------|
| `cmpq src, dst` | Computes `dst - src`; discards result | ZF, SF, CF, OF |
| `testq src, dst` | Computes `dst & src`; discards result | ZF, SF |

**The four flags:**

| Flag | Name | Set when |
|------|------|----------|
| **ZF** | Zero Flag | Result = 0 |
| **SF** | Sign Flag | Result is negative |
| **CF** | Carry Flag | Unsigned overflow |
| **OF** | Overflow Flag | Signed overflow |

### Conditional Jumps

| Instruction | Condition | Typical use after `cmp` |
|-------------|-----------|------------------------|
| `je` / `jz` | ZF=1 | equal |
| `jne` / `jnz` | ZF=0 | not equal |
| `jl` / `jnge` | SF≠OF | signed less than |
| `jg` / `jnle` | ZF=0 and SF=OF | signed greater than |
| `jle` | ZF=1 or SF≠OF | signed less-than-or-equal |
| `jge` | SF=OF | signed greater-than-or-equal |
| `jb` / `jc` | CF=1 | unsigned below |
| `ja` | CF=0 and ZF=0 | unsigned above |

### Unconditional Jump

```asm
jmp label   # Unconditional jump to label
```

> [!note]
> 

---

## The Stack

The stack is a region of memory used for function calls, local variables, and saving registers.

**Key properties:**
- **Grows downward** — pushing decrements `%rsp`; popping increments it
- **`%rsp` always points to the topmost (lowest address) valid data**
- **Each process has its own stack** — enforced by the OS on context switch

```
High address  ┌─────────────────┐
              │   (older frames) │
              ├─────────────────┤ ← %rbp (frame pointer)
              │  saved %rbp     │
              │  local vars     │
              │  saved regs     │
              ├─────────────────┤ ← %rsp (stack pointer, top of stack)
Low address   │  (free space)   │
```

### Stack Instructions

| Instruction | Equivalent operations | Effect on `%rsp` |
|-------------|----------------------|------------------|
| `pushq src` | `%rsp -= 8; mem[%rsp] = src` | decrements by 8 |
| `popq dst` | `dst = mem[%rsp]; %rsp += 8` | increments by 8 |
| `call label` | `pushq %rip; jmp label` | decrements by 8 |
| `ret` | `popq %rip` | increments by 8 |
| `leave` | `movq %rbp, %rsp; popq %rbp` | restores frame |

> [!note]
> 

> [!question]
> 

---

## System V Calling Convention (Linux / macOS / BSD)

The **System V AMD64 ABI** governs how functions call each other on x86-64 Unix-like systems.

### Argument Passing

- First 6 integer/pointer arguments: `%rdi`, `%rsi`, `%rdx`, `%rcx`, `%r8`, `%r9`
- Remaining arguments: pushed on the stack (right to left)
- Return value: `%rax` (second return value if needed: `%rdx`)

```c
// C:  int foo(int a, int b, int c, int d, int e, int f);
//     a → %rdi, b → %rsi, c → %rdx, d → %rcx, e → %r8, f → %r9
```

### Caller vs. Callee Responsibilities

| Responsibility | Registers |
|----------------|-----------|
| **Caller-saved** (caller must save if it cares) | `%rax`, `%rcx`, `%rdx`, `%rsi`, `%rdi`, `%r8`, `%r9`, `%r10`, `%r11` |
| **Callee-saved** (function must restore before returning) | `%rbx`, `%rbp`, `%rsp`, `%r12`, `%r13`, `%r14`, `%r15` |

### Stack Alignment

- **`%rsp` must be 16-byte aligned immediately before a `call` instruction**
- After `call` pushes the return address, `%rsp` is 8-byte aligned inside the callee
- Many SSE/AVX instructions require 16-byte alignment and will fault otherwise

### Red Zone

- The **128 bytes below `%rsp`** are reserved for the current function and will not be clobbered by signal handlers or interrupts
- Leaf functions (those that make no further calls) can use the red zone as temporary storage without adjusting `%rsp`

> [!note]
> 

> [!question]
> 

---

## Function Prologue and Epilogue

Every non-trivial function follows the same pattern to set up and tear down its stack frame.

### Prologue

```asm
pushq  %rbp          # Save caller's frame pointer
movq   %rsp, %rbp   # Set our frame pointer to current stack top
subq   $N, %rsp     # Allocate N bytes of local variable space (N must keep rsp 16-byte aligned)
```

### Epilogue

```asm
leave               # Equivalent to: movq %rbp, %rsp; popq %rbp
ret                 # Pop return address into %rip
```

### Complete Example

```c
// C source
int add(int x, int y) {
    int result = x + y;
    return result;
}
```

```asm
add:
    pushq  %rbp           # prologue: save caller's rbp
    movq   %rsp, %rbp     # prologue: set frame pointer
    subq   $16, %rsp      # allocate 16 bytes for local variable

    movl   %edi, -4(%rbp) # store x (arg1) as local
    movl   %esi, -8(%rbp) # store y (arg2) as local

    movl   -4(%rbp), %eax # load x
    addl   -8(%rbp), %eax # eax = x + y

    leave                  # epilogue: restore rsp and rbp
    ret                    # return (rax holds result)
```

> [!note]
> 

---

## System Calls on x86-64 Linux

A system call uses the `syscall` instruction. The kernel interface is:

| Register | Role |
|----------|------|
| `%rax` | Syscall number |
| `%rdi` | Argument 1 |
| `%rsi` | Argument 2 |
| `%rdx` | Argument 3 |
| `%r10` | Argument 4 (replaces `%rcx` which is clobbered by `syscall`) |
| `%r8` | Argument 5 |
| `%r9` | Argument 6 |
| `%rax` (after) | Return value (negative errno on error) |

```asm
# write(1, "Hello\n", 6)
movq  $1,   %rax    # syscall 1 = write
movq  $1,   %rdi    # fd = 1 (stdout)
leaq  msg(%rip), %rsi  # buf = address of "Hello\n"
movq  $6,   %rdx    # count = 6
syscall              # enter kernel; mode bit 1→0
```

The `syscall` instruction saves `%rip` and `%rflags`, switches to kernel mode (mode bit → 0), and jumps to the kernel's system call handler. `ret` from the handler restores and flips mode bit → 1.

> [!note]
> 

> [!question]
> 

---

## Summary

```
Machine model:    16 GPRs + rip + flags; flat memory
Register widths:  rax/eax/ax/al  (32-bit write clears upper 32)
AT&T syntax:      src, dst  |  %reg  |  $imm  |  (%reg)  |  size suffix
Operand types:    immediate ($42)  |  register (%rax)  |  memory ((%rax))
Memory addr:      disp(base, index, scale)
Key instrs:       mov/movz/movs  add/sub/imul  and/or/xor/shl/shr  lea
                  cmp/test  jmp/je/jne/jl/jg  push/pop  call/ret/leave  syscall
Flags:            ZF SF CF OF  (set by cmp/test/arithmetic)
Stack:            grows down; rsp=top; push decrements; pop increments
Calling conv:     args rdi/rsi/rdx/rcx/r8/r9; return rax
                  callee saves: rbx rbp rsp r12-r15
                  16-byte alignment before call
Prologue:         push %rbp; mov %rsp,%rbp; sub $N,%rsp
Epilogue:         leave; ret
Syscall:          rax=number; args in rdi/rsi/rdx/r10/r8/r9; syscall instr
```
