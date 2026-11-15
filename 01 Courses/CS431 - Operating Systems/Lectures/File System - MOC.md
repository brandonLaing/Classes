---
tags: [CS431, operating-systems, file-system, directory, FCB, inode, allocation, contiguous, linked, FAT, indexed, free-space, open-file-table, MOC]
topic: File System
type: moc
course: CS431
---

# File System — Map of Contents

## Core Concepts
- [[File System#What is a File System?|File System Overview]]
- [[File System#The Disk as a Block Array|Disk as Block Array]]
- [[File System#Files|Files — Byte Stream, Sequential vs Direct, Extensions vs Magic Numbers]]
- [[File System#File Directories|Directories — Role, Paths, Operations]]
- [[File System#Five Directory Structure Types|Five Directory Structure Types]]
- [[File System#File Control Block (FCB) and i-node|FCB / i-node]]
- [[File System#Where Metadata Is Stored|Metadata Storage Approaches]]
- [[File System#Directory Entry Structures|Directory Entry Structures]]
- [[File System#Finding a File's Blocks — Allocation Methods|Allocation Method Criteria]]
- [[File System#Contiguous Allocation|Contiguous Allocation]]
- [[File System#Linked Allocation and the FAT|Linked Allocation + FAT]]
- [[File System#Indexed Allocation|Indexed Allocation]]
- [[File System#The Unix i-node|Unix i-node (Direct / Indirect Block Pointers)]]
- [[File System#Free-Space Management|Free-Space Management]]
- [[File System#Operations on Files|File Operations (Create/Delete/Open/Read/Write)]]

---

## Five Directory Structure Types

| Type | Sharing | Subdirs | Cycles | Example |
|------|---------|---------|--------|---------|
| **Single-Level** | No | No | No | Apple DOS, CP/M |
| **Two-Level** | No | No (per user) | No | CTSS |
| **Tree** | No | Yes | No | Linux, macOS, Windows |
| **DAG** | Hard links (ref count) | Yes | No | Unix hard links |
| **General Graph** | Symlinks | Yes | Possible | All modern OSes |

---

## FCB / i-node Fields

| Field | Description |
|-------|-------------|
| Name | File name |
| Type | Regular, directory, symlink, device |
| Size | Bytes |
| Permissions | Owner/group/other r/w/x |
| Disk location | Block pointers |
| Timestamps | Created, modified, accessed |

---

## Metadata Storage Approaches

| Approach | Where metadata lives | Speed |
|----------|---------------------|-------|
| All in directory entry | Single record | Slowest (large entries) |
| Name + pointer in entry, attributes in FCB | Split | Medium |
| Critical in entry, rest in FCB | Split | Fastest common case |

---

## Allocation Method Criteria

| Criterion | Question |
|-----------|---------|
| **Direct access** | Can block n be reached without reading 0 to n−1? |
| **Space overhead** | Metadata cost per file? |
| **Fragmentation** | Unusable gaps on disk? |
| **Growth** | Can the file be extended without moving it? |

---

## Allocation Method Comparison

| Method | Direct access | Ext. frag | Growth | Overhead/file |
|--------|--------------|-----------|--------|---------------|
| **Contiguous** | Arithmetic | **Yes** | **Blocked** | 2 numbers |
| **Linked** | Walk from start | None | 1 block/time | Pointer per block |
| **Linked + FAT** | Fast if cached | None | 1 block/time | 1 FAT entry/block on volume |
| **Indexed** | 2 accesses | None | Until index full | 1 whole block |
| **i-node** | 1–4 accesses | None | To ≈ 4 TiB | 12 direct + indirection on demand |

---

## Contiguous Allocation

```
FCB: start = 19, length = 4
byte offset b  →  block  start + (b / block_size)
```
Fatal flaw: cannot grow past the next file's start block.
Still used: CD-ROM / DVD (read-only; files never grow).

---

## Linked Allocation + FAT

```
FCB: first = 9
block 9 → block 16 → block 1 → block 10 → null
```
FAT fix: move all pointers into one in-memory table.
- No disk access to follow chain (FAT cached in RAM)
- FAT-16 / FAT-32 keep two copies for redundancy

---

## Indexed Allocation

```
FCB: index = 24
index block 24:  9 → 16 → 1 → 10 → nil
byte offset b  →  index[ b / block_size ]
```
Cost: one full block of overhead even for a 1-byte file.

---

## Unix i-node Structure

| Field | Blocks reachable | Disk accesses |
|-------|-----------------|---------------|
| 12 direct pointers | 12 | **1** |
| 1 single indirect | 1,024 | 2 |
| 1 double indirect | 1,048,576 | 3 |
| 1 triple indirect | 1,073,741,824 | 4 |

*(4 KB blocks, 4-byte block numbers → 1,024 pointers/block)*

```
max file = 12 + 1024 + 1024^2 + 1024^3 blocks
         × 4,096 bytes/block  ≈  4.004 TiB
```

12 direct pointers → first **48 KiB** with 1 disk access. Most files never touch an indirect block.

---

## Free-Space Management

| Method | How | Trade-off |
|--------|-----|-----------|
| **Bit vector** | 1 bit/block; 1 = free | Fast scan; 32 MiB RAM per TiB disk |
| **Linked list** | Each free block → next free block | Zero extra space; slow for consecutive blocks |
| **Grouping** | First free block stores n next free block numbers | Batch version of linked list |
| **Counting** | (start, run-length) pairs | Compact when free space comes in runs |

Bit vector size: 4 KB blocks, 1 TiB disk = **32 MiB** in RAM.

---

## Open File Table (OFT) — File Operations

### Open

```
1. Check permissions
2. Find free OFT entry
3. Copy FCB metadata into OFT entry
4. Return OFT index (file descriptor) to process
```

OFT entry fields: `r/w buffer | pos | len | prot | fcb pointer`

### Read — `read(i, m, n)`

```
1. Verify permissions (OFT)
2. Read n bytes from disk at pos
3. Copy to memory address m
4. Update OFT pos += n
```

Two processes → two OFT entries → independent positions on the same file.

### Write — `write(i, m, n)`

```
1. Verify write access (OFT)
2. Copy n bytes from memory m to file
3. Update position; allocate new blocks if needed
4. Modify FCB (new size) and OFT (new pos)
```

### Create / Delete

| Op | Steps |
|----|-------|
| **Create** | Allocate new FCB; reserve directory entry |
| **Delete** | Free FCB + directory entry; mark blocks available; OS checks no process is using it |

---

## Related Topics

| Topic | Link |
|-------|------|
| Disk Scheduling | [[Disk Scheduling]] |
| Virtual Memory | [[Virtual Memory]] |
| Memory Management | [[Memory Management]] |
