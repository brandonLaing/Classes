---
type: concept
courses: [CS431]
aliases: ["inode", "File Control Block", "FCB"]
tags: [operating-systems, file-systems]
---
# i-node

**In one sentence:** The Unix file control block — a fixed-size structure holding a file's meta-data and pointers to its data blocks.

## Contents
Owner, permissions (rwx for user/group/other), size, timestamps, link count, and block pointers: **direct**, **single indirect**, **double indirect**, **triple indirect**. The file *name* lives in the directory entry, not the i-node.

## Why the indirect levels
Small files are fast (direct pointers); huge files are still possible (multi-level indirection) — a multi-level index, like a tree.

## Cross-class
- Multi-level index ↔ DB indexes / B-trees → [[Storage, Files & Indexing]].
- Permission bits are an ACL → [[Access Control]].

## Related
- [[File System#The Unix i-node|File System]] · [[File System#File Control Block (FCB) and i-node|FCB]] · [[File System#Indexed Allocation|indexed allocation]]
