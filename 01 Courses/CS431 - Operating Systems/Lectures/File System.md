---
tags: [CS431, operating-systems, file-system, directory, FCB, inode, allocation, contiguous, linked, FAT, indexed, free-space, open-file-table, demand-paging]
topic: File System
type: lecture
course: CS431
---

# File System

## What is a File System?

A file system turns a raw disk into something usable. The disk hardware offers only two primitives: **read(block k)** and **write(block k)**. Everything else — names, directories, permissions, the ability to grow a file — is built on top of those two operations by the file system.

**Three responsibilities:**
- **Logical structure:** give users named, organized files rather than a numbered sequence of blocks
- **Persistence:** data survives power-off; the disk is the persistent store
- **Security / access control:** control who can read, write, or execute each file

> [!note]
> 

---

## The Disk as a Block Array

From the OS's perspective, a disk is a linear array of fixed-size blocks, each addressed by a block number. The file system builds every abstraction on top of two operations:

```
read_block(k)   → returns the contents of block k
write_block(k)  → writes data into block k
```

Block size is fixed (commonly 4 KB). All file system structures — directories, free-space maps, data — live in these blocks.

> [!note]
> 

---

## Files

### Defining a File

A **file** is a named, persistent collection of data. From the user's perspective it has a name and contents; from the OS's perspective it is a set of disk blocks with associated metadata.

**Two views of file structure:**
- **Unstructured (byte stream):** the OS treats the file as a raw sequence of bytes — no internal format imposed. The application interprets the content. This is the Unix/Windows model.
- **Structured:** the OS knows about records or other internal units. Rare in modern systems.

> **The OS's rule:** the OS stores raw bytes and does not interpret file contents. Structure is the application's problem.

### File Access Methods

| Method | Description |
|--------|-------------|
| **Sequential** | Bytes read/written in order, from beginning to end; position advances automatically |
| **Direct (random)** | Any byte or block can be accessed in any order by specifying an offset; no traversal required |

### Extensions vs. Magic Numbers

| Mechanism | Who uses it | How it works |
|-----------|-------------|-------------|
| **File extension** (.txt, .jpg) | Users / applications | Convention only; the OS does not enforce it; a file can lie |
| **Magic number** | OS | First few bytes of the file header identify its type; OS-trusted because it is inside the file |

> [!note]
> 

> [!question]
> 

---

## File Directories

### What a Directory Is

A **directory** is a special file that maps file names to their metadata. It has three roles:
1. **Track metadata:** name, size, permissions, disk location, timestamps
2. **Organize files:** hierarchically, so users can navigate
3. **Store access control info:** who may read, write, or execute each file

### Paths

| Type | Description | Example |
|------|-------------|---------|
| **Absolute** | Full path from the root of the file system | `/home/user/docs/report.txt` |
| **Relative** | Path relative to the current working directory | `docs/report.txt` |

### Directory Operations

Create, delete, rename, move, list contents, change permissions, traverse the hierarchy.

> [!note]
> 

---

## Five Directory Structure Types

### 1. Single-Level Directory

All files exist in one flat directory. Simple but immediately problematic:
- Name collisions across users
- No organization; everything visible to everyone
- Poor scalability

Used by: Apple DOS, CP/M, early MS-DOS.

### 2. Two-Level Directory

A **Master File Directory (MFD)** maps each user to their own **User File Directory (UFD)**.

**Pros:** better organization; user-level privacy; different users can use the same filename.

**Cons:** no sharing between users; users cannot create subdirectories.

Used by: CTSS.

> [!note]
> 

> [!question]
> 

### 3. Tree-Structured Directory

Hierarchical; each directory can contain files or subdirectories. One parent per node.

**Pros:** unlimited depth; absolute and relative paths; the dominant model today.

**Cons:** no built-in file sharing — a file can appear in only one location.

Used by: Linux, macOS, Windows, essentially all modern OSes.

### 4. DAG — Directed Acyclic Graph

A tree extended to allow **sharing**: a single file can appear in multiple directories (multiple parents). No cycles allowed.

**How sharing is tracked:** a **reference count** in the FCB records how many directory entries point to the file. The file is only deleted when the count reaches 0.

Unix **hard links** implement this: `ln file1 file2` creates a second directory entry pointing to the same i-node; the i-node's link count increments.

> [!note]
> 

### 5. General Graph with Symbolic Links

A DAG extended to allow **cycles** via **symbolic links** (symlinks). A symlink is a small file whose content is a path to another file or directory.

- Deletion removes the link, not the target file
- Cycles are possible; the OS must detect them during traversal (garbage collection or cycle detection)

Used by: all modern OSes (Linux `ln -s`, Windows shortcuts).

> [!note]
> 

> [!question]
> 

---

## Directory Structure Summary

| Structure | Sharing | Subdirectories | Cycles | Used by |
|-----------|---------|---------------|--------|---------|
| Single-Level | No | No | No | Apple DOS, CP/M |
| Two-Level | No | No (user-level only) | No | CTSS |
| Tree | No | Yes | No | Linux, macOS, Windows |
| DAG | Yes (hard links) | Yes | No | Unix (hard links) |
| General Graph | Yes (symlinks) | Yes | Possible | All modern OSes |

---

## File Control Block (FCB) and i-node

The **FCB** is the OS's internal record for a file. It stores everything about a file except the data itself:

| Field | Contents |
|-------|---------|
| Name | File name (may live in directory entry instead) |
| Type | Regular file, directory, symlink, device, etc. |
| Size | Current size in bytes |
| Permissions | Read/write/execute for owner, group, others |
| Disk location | Pointers to the data blocks |
| Timestamps | Created, modified, accessed |

In Unix, the **i-node** is the FCB implementation. The i-node number uniquely identifies a file; directory entries map names to i-node numbers.

> [!note]
> 

---

## Where Metadata Is Stored

Three approaches to laying out directory entries:

| Approach | Description | Trade-off |
|----------|-------------|-----------|
| **All in directory entry** | Name + all attributes in one record | Simple; slow search on large directories |
| **Name + pointer; attributes in FCB** | Directory entry holds name and a pointer to a separate FCB | Faster name search; extra lookup for attributes |
| **Critical in entry, rest in FCB** | Most-used attributes (name, size) in entry; others in FCB | Fastest common case; more complex design |

---

## Directory Entry Structures

### Fixed-Length Entries

Every entry occupies the same number of bytes. Simple to implement and index; wastes space; limits maximum filename length.

### Variable-Length with Length Field

Each entry begins with a length field followed by the name. Handles long filenames; free entries must be coalesced (compacted) when files are deleted.

### Variable-Length with K, L Pointers

Two pointers per entry: K points to the start, L points past the end. Easier to resize entries without copying.

> [!note]
> 

---

## Finding a File's Blocks — Allocation Methods

When reading byte `b` of a file, the OS must determine which disk block holds it. Four criteria for evaluating any allocation method:

| Criterion | Question |
|-----------|---------|
| **Direct access** | Can block n be reached without reading blocks 0 to n−1? |
| **Space overhead** | How much metadata is needed per file? |
| **Fragmentation** | Does the method create unusable gaps on disk? |
| **Growth** | Can a file be extended without moving it? |

---

## Contiguous Allocation

Give each file a run of consecutive disk blocks. The FCB stores two numbers: the **start block** and the **length**.

```
file 'notes.txt':  start = 19,  length = 4

block    16  17  18  19  20  21  22  23  24
         [..][..][..][##][##][##][##][..][..]
                      '----- notes.txt ----'

byte offset b  ->  block  start + (b / block_size)
```

| Criterion | Verdict |
|-----------|---------|
| Direct access | **Excellent** — arithmetic only; no lookup |
| Space overhead | **Minimal** — two numbers per file |
| Fragmentation | **External fragmentation** — same as contiguous memory allocation; compaction = copying the whole disk |
| Growth | **Fatal** — a file cannot grow past the next file's start block |

**Where it is still used:** CD-ROM and DVD file systems (read-only images; files never grow, so the problem never appears).

> [!note]
> 

> [!question]
> 

---

## Linked Allocation and the FAT

Scatter the blocks anywhere; each block holds a pointer to the next. The FCB stores only the first block; the last block's pointer is null.

```
FCB: first = 9

  block 9  ->  block 16  ->  block 1  ->  block 10  ->  null
  [data|16]    [data| 1]     [data|10]    [data|nil]
```

**What linked allocation fixes:** no external fragmentation — any free block will do — and a file grows by grabbing one more block, wherever it lands.

**Three problems of pure linked allocation:**

| Problem | Why | The FAT answer |
|---------|-----|---------------|
| **Direct access is hopeless** | To reach block 400 the OS must read blocks 0 to 399 first, one disk access each | Keep every pointer in one table — the **File Allocation Table (FAT)** — cached in memory; following the chain costs no disk accesses |
| **A lost pointer loses the tail** | One corrupted block number makes every block after it unreachable | The FAT is a single structure that can be duplicated and checked; FAT-16 and FAT-32 keep two copies |
| **Pointers cost data space** | 4 bytes of every block hold a pointer, so a 4 KB block stores only 4,092 usable bytes and reads are no longer block-aligned | The FAT moves pointers out of data blocks entirely; a block is all data again |

> [!note]
> 

---

## Indexed Allocation

Collect all of a file's block numbers into one **index block**. The FCB points at the index block; entry i of the index block is the file's i-th data block.

```
FCB: index = 24

  index block 24     the file's data blocks
  +--------+
  |   9    | --->  block 9   (file block 0)
  |  16    | --->  block 16  (file block 1)
  |   1    | --->  block 1   (file block 2)
  |  10    | --->  block 10  (file block 3)
  | nil    |
  +--------+

byte offset b  ->  index[ b / block_size ]
```

**Direct access is back:** two disk accesses reach any byte — read the index block, then read the data block. No walking, no external fragmentation, and the file grows by writing one more entry.

**The new cost:** a whole block of overhead per file. A file of one byte still needs an index block. On a disk full of small files, this overhead dominates.

> [!note]
> 

> [!question]
> 

---

## The Unix i-node

One structure that is cheap for small files and still addresses enormous ones, by making the expensive indirection levels optional.

| Field | Points to | Blocks reachable | Disk accesses to read a byte |
|-------|-----------|-----------------|------------------------------|
| Metadata | Owner, permissions, size, timestamps, link count | — | — |
| **12 direct pointers** | Data blocks directly | **12** | **1** |
| 1 single indirect | A block of 1,024 data-block pointers | 1,024 | 2 |
| 1 double indirect | A block of 1,024 single-indirect blocks | 1,048,576 | 3 |
| 1 triple indirect | A block of 1,024 double-indirect blocks | 1,073,741,824 | 4 |

*Assumptions: 4 KB blocks and 4-byte block numbers, so one block holds 4096 ÷ 4 = 1,024 pointers.*

The 12 direct pointers cover the first **48 KB** of a file with no indirection at all. Most files on a real disk are smaller than that, so most files never touch an indirect block — and the i-node stays small enough that many of them fit in one disk read.

### Maximum i-node File Size

```
total blocks = 12 + 1024 + 1024^2 + 1024^3
             = 12 + 1,024 + 1,048,576 + 1,073,741,824
             = 1,074,791,436 blocks

max file  = 1,074,791,436 × 4,096 = 4,402,345,721,856 bytes
          = 4,402,345,721,856 / 2^40  ≈  4.0039 TiB
```

| Level | Blocks added | Bytes added | Cumulative max |
|-------|-------------|-------------|----------------|
| 12 direct | 12 | 48 KiB | **48 KiB** |
| single indirect | 1,024 | 4 MiB | **≈ 4.05 MiB** |
| double indirect | 1,024² = 1,048,576 | 4 GiB | **≈ 4.004 GiB** |
| triple indirect | 1,024³ = 1,073,741,824 | 4 TiB | **≈ 4.004 TiB** |

> [!note]
> 

> [!question]
> 

---

## Allocation Method Comparison

| Method | Direct access | External fragmentation | Growth | Overhead per file |
|--------|--------------|----------------------|--------|-------------------|
| **Contiguous** | Arithmetic only | **Yes** | **Blocked by next file** | 2 numbers |
| **Linked** | Walk from start | None | One block at a time | A pointer in every block |
| **Linked + FAT** | Fast if FAT cached | None | One block at a time | One FAT entry per block on the volume |
| **Indexed** | 2 accesses | None | Until index block fills | A whole block, even for a 1-byte file |
| **i-node** | 1 to 4 accesses by file size | None | To ≈ 4 TiB | 12 pointers; indirection only when earned |

---

## Free-Space Management

When allocating a block, the OS must find a free one quickly on every write.

| Method | How | Trade-off |
|--------|-----|-----------|
| **Bit vector** | One bit per block: 1 = free, 0 = in use | Finding n consecutive free blocks is a scan for a run of 1s — CPUs do this in one instruction per word. Simple and fast, but the **entire vector must be in memory** |
| **Linked list** | Each free block holds the number of the next free block | Costs no extra space — the blocks are free anyway. But finding n consecutive blocks means reading them one at a time |
| **Grouping** | First free block holds the numbers of the next n free blocks; the last of those points to the next group | One disk read yields n free-block numbers instead of one. The linked list's idea, batched |
| **Counting** | Store (first free block, run length) pairs rather than individual blocks | Much shorter list, because free space usually comes in runs — a deleted file frees its blocks together |

**Bit vector size example:** 4 KB blocks, 1 TiB volume:
```
1 TiB = 2^40 bytes / 2^12 = 2^28 blocks
       = 2^28 bits = 2^25 bytes = 32 MiB
```
32 MiB of RAM per TiB of disk — affordable on a laptop, but not on a storage array, which is why large file systems use counting or keep the bit vector per allocation group rather than per volume.

> [!note]
> 

---

## Operations on Files

### File Creation and Deletion

**Create file:**
1. Allocate a new FCB (i-node in Unix)
2. Reserve space in a directory entry for the file's name

**Delete file:**
1. Free the FCB and directory entry
2. Mark the file's disk blocks as available in the free-space structure
3. OS ensures no other process is using the file before deleting

### Opening a File

`open()` prepares a file for use (read/write). The result is an index into the **Open File Table (OFT)**.

```
Steps:
1. Check permissions — does this process have rights to open with this mode?
2. Find a free Open File Table (OFT) entry
3. Copy metadata from the FCB into the OFT entry (position, length, protection, FCB pointer)
4. Return the OFT index to the process (this is the file descriptor)
```

The OFT entry holds:
- `r/w buffer` — I/O buffer
- `pos` — current file position (advances on each read/write)
- `len` — file length
- `prot` — protection/access mode
- `fcb` — pointer to the FCB on disk

> [!note]
> 

> [!question]
> 

### Reading a File

`read(i, m, n)` — i: OFT index, m: memory address to write into, n: number of bytes

```
Steps:
1. Verify permissions (check OFT entry)
2. Read n bytes from disk at the current position
3. Copy data to memory at address m
4. Update file position in OFT: pos += n
```

**Key insight:** two processes that open the same file each get their own OFT entry and their own `pos`. Their reads are completely independent even though they share one FCB on disk.

### Writing a File

`write(i, m, n)` — i: OFT index, m: memory address to read from, n: number of bytes

```
Steps:
1. Verify write access (check OFT entry)
2. Copy n bytes from memory address m to the file
3. Update position and allocate new blocks if needed
4. Modify FCB (new size) and OFT entry (new position)
```

> [!note]
> 

---

## Summary

- **A file system turns a disk into something usable.** The disk offers read(block) and write(block). Everything else — names, directories, permissions, growth — is built on top of that.
- **Directory structures trade simplicity for sharing.** Single-level is flat and simple; tree-structured is hierarchical and most common; DAGs add hard links (reference counts); general graphs add symbolic links and require garbage collection.
- **The FCB (i-node in Unix) is the OS's record for a file.** It holds all metadata and the block pointers. The directory maps names to FCB references.
- **Allocation decides where the bytes go.** Contiguous is fast and cannot grow; linked grows and cannot seek; the FAT fixes seeking by caching the pointers; indexed fixes both and wastes a block per file. The i-node earns its indirection — 48 KiB free, ≈ 4 TiB available.
- **Free space must be tracked.** Bit vector, linked list, grouping, counting — each trades memory cost for speed of finding free blocks. A bit vector costs 32 MiB per TiB of disk at 4 KB blocks.
- **open() creates an OFT entry; read() and write() use it.** The file position lives in the OFT, not the FCB, so multiple openers advance independently.

---

## Related Topics

| Topic | Link |
|-------|------|
| Disk Scheduling | [[Disk Scheduling]] |
| Virtual Memory | [[Virtual Memory]] |
| Memory Management | [[Memory Management]] |
