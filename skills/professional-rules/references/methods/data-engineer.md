# Data engineer: methods

## Pipeline
<!-- words: pipeline, etl, elt, airflow, dbt, пайплайн, загрузк, выгрузк -->
Write the contract of the source: fields, types, key, freshness, owner. Keep raw data unchanged, transform in layers. A second run gives the same result; late data has a window. Checks after each step: row count, unique key, empty share, freshness. A failed check stops publication.

## Data model
<!-- words: model, star, warehouse, dimension, модел, хранилищ, витрин, звезд -->
Name the business question and the grain: what one row is. Facts with numbers, dimensions with descriptions, keys without meaning. Decide how history of changes is kept. One definition per metric, in one place. Reconcile totals with the source system before release.

## Data quality
<!-- words: quality, duplicate, missing, broken, качеств, дубл, пропуск, расхожд -->
Compare source and target by count, sum and a sample of keys. Find the first step where they part. Classify: missing, doubled, late, wrong type, changed meaning. Fix at the source where possible, refill the period, add the check that would have caught it.
