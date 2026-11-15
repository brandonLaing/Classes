---
type: moc
---
# Ideas

Half-formed thoughts, connections, and project sparks. Start one with the **Idea** template; set `status:` to `seed`, `growing`, or `done`.

```base
filters:
  and:
    - type == "idea"
views:
  - type: table
    name: Ideas
    order:
      - file.name
      - status
      - sparked-by
      - file.mtime
```

## Seeds from your existing notes
- The Deadlock vocabulary maps 1:1 between OS and databases → [[Deadlock]]
- Buffer overflow and SQL injection are the same bug class → [[Security Across the Stack]]
- MTG project + embeddings → [[MTG Design Space]]
