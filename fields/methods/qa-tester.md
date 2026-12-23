# QA tester: methods

## Test plan
<!-- words: plan, cases, test case, checklist, план, кейс, чек-лист, чеклист, сценари -->
Start with risk: what costs most if it breaks. For each function: main path, borders (0, 1, max, max+1), wrong input, rights, interruption, repeat. Join combinations in pairs, not all with all. Each case has steps, data and one expected result. State what will not be tested.

## Bug report
<!-- words: bug, defect, issue, баг, дефект, ошибк -->
Title: what, where, under what condition. Environment and version, shortest steps, expected, actual, how often, picture or log. Severity (harm) apart from priority (order). Search for a duplicate, check on a second device. One defect per report.

## Automation
<!-- words: automat, e2e, playwright, selenium, cypress, автотест, автоматиз -->
Automate what is stable, repeated and costly by hand. Many unit tests, fewer on interfaces, a few whole paths. Each test makes its own data and does not depend on order. Find elements by role or text. No fixed pauses. A flaky test is fixed or removed within days.
