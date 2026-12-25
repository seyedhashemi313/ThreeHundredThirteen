---
layout: default
title: Security architecture
lang: en
dir: ltr
language_name: English
permalink: /architecture/security-architecture.html
---
# Security architecture

## Trust boundaries
Treat clients, player-created content, public APIs, third-party services, administrators and automation as distinct trust zones. Never trust client-supplied balances, permissions, ownership or moderation outcomes.

## Core controls
- Strong authentication and secure account recovery.
- Role-based access, least privilege and periodic access review.
- Multi-factor authentication for privileged accounts.
- Server-side validation, input validation and output encoding.
- Encryption in transit and at rest.
- Secret management and dependency scanning.
- Rate limits, abuse detection and bot resistance.
- Tamper-evident audit trails for high-impact actions.
- Secure backup, restore and key rotation procedures.

## Threat scenarios
Model account takeover, credential stuffing, injection, privilege escalation, payment fraud, ledger manipulation, collusion, denial of service, data exfiltration, moderator abuse, malicious content and supply-chain compromise.

## Secure development
Threat-model at design time; review code; run static/dynamic analysis; maintain dependency inventories; patch vulnerabilities; test authorisation boundaries; conduct independent penetration tests before launch.

## Incident response
Define incident commander, severity, containment, evidence handling, legal/privacy escalation, player communication, recovery and postmortem. Prepare to disable a compromised feature without destroying unrelated world state.

## Release gate
No critical or high-severity unresolved vulnerability in exposed high-risk paths. Document accepted residual risks, owners and expiry dates.
