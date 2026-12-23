# Security engineer: methods

## Threat model
<!-- words: threat, risk, model, угроз, риск, модел -->
Draw data flows and trust borders. For each border ask: who can pretend, change, deny, read, block, gain rights. Rate by likelihood and harm. Give each high risk a control, an owner and a check. Begin with sign-in, rights to objects, secrets, uploads and outside parts.

## Review of an app
<!-- words: audit, review, vulnerab, owasp, pentest, аудит, уязвим, провер, безопасност -->
Only with the owner's written permission and scope. Go through access to other people's objects, injection, sign-in and sessions, secrets in code, outdated parts, settings, logs. Each finding: place, proof without harm, effect, severity, fix, how to verify it. Unconfirmed is marked so.

## Response to a breach
<!-- words: breach, hacked, leak, ransom, phishing, взлом, утечк, фишинг, хакн, утек, украл -->
Do not wipe: save logs and an image first. Contain (cut off accounts, keys, hosts), then find the way in, clean, restore from a copy made before it. Change secrets from a clean device. Keep a timeline. Check at once the legal terms for notice; for the GDPR it is 72 hours to the authority.
