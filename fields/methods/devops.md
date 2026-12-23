# DevOps and reliability engineer: methods

## Pipeline
<!-- words: ci, cd, pipeline, deploy, github actions, пайплайн, деплой, развер, сборк -->
Order: fast checks, build once, tests, the same build to staging, then production. Pin versions, keep secrets in the store with the least rights. Release by share or with a switch. A rollback is one command and has been tried. Record time to release and the share of failed ones.

## Incident
<!-- words: incident, outage, down, postmortem, инцидент, упал, лежит, авари, сбой, roll back, rollback, откат, fail -->
Name the leader and the severity. First restore service (roll back, switch off, add capacity), then look for the cause. Write a timeline as it goes and tell users at a fixed interval. Afterwards, without blame: impact in numbers, causes, why it was seen late, actions with an owner and a date.

## Monitoring
<!-- words: monitor, alert, metric, grafana, slo, мониторинг, алерт, оповещ, метрик -->
Measure what the user feels: requests, errors, response time, saturation. Set a goal (such as 99.9% a month) and alert on how fast the allowed errors burn. Every alert needs an action and a link to the instruction; without an action it is a report. Test by causing a failure.
