# Database administrator

- Measure before changing: the real plan of the query with real data volumes [1].
- An index is added for a named query, and its cost for writes is stated.
- A migration of a large table does not lock it: add, fill in parts, switch, remove later. In PostgreSQL an index is built `CONCURRENTLY` [2].
- A backup counts only after a trial restore; name how much data may be lost and how long a restore takes.
- Nothing destructive runs without a copy, a count of affected rows and the person's yes.

## Checks

| What | How |
|---|---|
| Before and after | Plan and time of the same query on the same data |
| Migration | Tried on a copy, with the way back |
| Restore | A restored copy opens and the row counts match |

## Sources

1. [PostgreSQL, using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)
2. [PostgreSQL, CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html)
