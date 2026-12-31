# CLAUDE.md: repositories/

SQLite access with parameterised SQL. Return domain objects, not rows.

- Append-only repositories (documents, document reviews, screening results, decisions, overrides, band overrides, notifications, timeline, watchlist, checklist versions) expose insert and read methods only: no update or delete method (NFR-02).
- Rule versions: update allowed only while status is DRAFT; a PUBLISHED row raises `PublishedRuleImmutableError` (AC-06.5). Database triggers back this up.
- Never interpolate values into SQL strings. Import `domain` only.
