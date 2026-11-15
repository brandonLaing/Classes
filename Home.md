---
type: home
---
# Home

> One vault for every class. Course material lives in its course folder; **ideas live in Concepts, and Bridges connect them across classes.**

## Courses
| Course | Term | Hub |
|---|---|---|
| CS304 | Fall 2026 | [[CS304 - Computer Ethics]] |
| CS361 | Fall 2026 | [[CS361 - Cybersecurity]] |
| CS431 | Fall 2026 | [[CS431 - Operating Systems]] |
| CS461 | Fall 2026 | [[CS461 - Artificial Intelligence]] |
| CS470 | Fall 2026 | [[CS470 - Database Systems]] |
| CS490 | Previous term | [[CS490 - Generative AI]] |

## Bridges — topics that span classes
- [[Concurrency & Transactions]] — CS431 ↔ CS470
- [[Security Across the Stack]] — CS361 ↔ CS431 ↔ CS470 ↔ CS304
- [[Storage, Files & Indexing]] — CS431 ↔ CS470
- [[Search & Retrieval]] — CS470 ↔ CS490 ↔ CS461
- [[What Is Intelligence]] — CS461 ↔ CS490
- [[Ethics & Bias in Computing]] — CS304 ↔ CS461 ↔ CS490 ↔ CS361

## Browse
- ![[Concepts.base]]
- [[Ideas]] · [[Templates/Template - Class Note|Templates]]

---

## How this vault works

```
00 Inbox/      → anything new lands here; sort it later
01 Courses/    → one folder per class: hub note, Class Notes, Lectures, Slides
02 Concepts/   → one idea per note, shared by every class that uses it
03 Bridges/    → a topic seen from several classes, side by side
04 Ideas/      → your own thoughts, questions, project sparks
Templates/     → insert with the "Templates: Insert template" command
```

**The loop**
1. **In class** — write fast in a *Class Note* (`CS431 2026-09-30`). Don't organize yet.
2. **After class** — when a term matters, wrap it in `[[ ]]`. If a concept note exists, you're linked. If not, create it in `02 Concepts/` with the *Concept* template.
3. **Tag the class** — add the course code to the concept's `courses:` property. A concept with 2+ courses is a bridge candidate.
4. **Bridge it** — when the same idea shows up in two classes, make or extend a note in `03 Bridges/` comparing how each class treats it.
5. **Capture sparks** — any "huh, this is like…" thought becomes a note in `04 Ideas/`.

**Naming**
- Class notes: `CODE YYYY-MM-DD` (e.g. `CS470 2026-08-27`)
- Concepts: the plain term (`Deadlock`, `Attention`), never prefixed with a course
- Properties used everywhere: `type` (class-note, lecture, moc, concept, bridge, idea) and `course` / `courses`
