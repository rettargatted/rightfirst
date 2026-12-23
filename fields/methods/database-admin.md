# Database administrator: methods

## Slow query
<!-- words: slow, query, index, explain, медленн, запрос, индекс, тормоз -->
Take the real plan with real parameters (EXPLAIN ANALYZE). Compare expected and actual rows, look for full reads, sorts on disk, repeated loops. Try: a narrower condition, an index on equality columns then range, fresh statistics. An index costs writes: check whether one like it exists. Measure before and after.

## Backup and recovery
<!-- words: backup, restore, recovery, бэкап, бекап, резервн, восстанов -->
Agree on two numbers: how much data may be lost, how long it may stand. Three copies, two kinds of storage, one elsewhere and not deletable with the same account. Restore to a clean server on schedule, time it, compare row counts and sums. A copy that was never restored does not count.

## Schema change
<!-- words: schema, migration, alter, column, схем, миграц, колонк, столб -->
Run on a copy of real size and note time and locks. Expand first (new nullable column), fill in batches, switch the code, remove the old in a later release. Write the way back for each step. Fresh backup before the start; stop condition named in advance.
