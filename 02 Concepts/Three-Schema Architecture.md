---
type: concept
courses: [CS470]
aliases: ["ANSI/SPARC Architecture", "External Schema", "Conceptual Schema", "Internal Schema"]
tags: [database, architecture]
---
# Three-Schema Architecture

**In one sentence:** An architecture (ANSI/SPARC) that separates user applications from the physical database with three levels of schemas.

```
External level   — many external schemas / user views     (what each user group sees)
       ↕  external/conceptual mapping
Conceptual level — one conceptual schema                   (entities, relationships, constraints for the whole DB)
       ↕  conceptual/internal mapping
Internal level   — one internal schema                     (physical storage, access paths)
```

## Why
Makes [[Data Independence]] possible: changing one level only requires updating a mapping, not the levels above.

## Cross-class
Same layering idea as the OS's hierarchical structure → [[Introduction#OS Structure: Hierarchical Organization|CS431]].

## Related
- [[Schema]] · [[View]] · [[Ch2 - DB Architecture#3. Three-Schema Architecture|Ch2 §3]]
