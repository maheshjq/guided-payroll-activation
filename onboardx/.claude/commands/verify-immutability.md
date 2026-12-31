---
description: Run the architecture tests that prove published rules, approved cases, band overrides and append-only tables are immutable (NFR-02, NFR-05, NFR-08).
allowed-tools: Bash(python -m pytest:*), Bash(lint-imports:*), Read, Grep
---

From `backend/`:

1. `python -m pytest tests/architecture -q -k "immutable or append_only or approved or band_override or migration"`
2. `python -m pytest tests/ac -q -k "ac06_5 or ac05_4 or ac08_3 or ac08_4"`
3. `lint-imports`

Report each test with pass or fail. If any expected test is missing (published rule immutable, approved case unmodifiable, band change needs override record, append-only triggers, migration checksum), say so and suggest the archtest-author-agent.
