---
layout: default
title: "03 · Functional requirements"
lang: en
dir: ltr
language_name: English
permalink: /requirements/en/03-functional-requirements.html
---
# 03. Functional requirements

Priorities: **P0** safety/foundational blocker; **P1** core experience; **P2** post-validation expansion; **P3** exploratory. Priority is not an implementation promise.

## Accounts and player
- **FR-ACC-001 (P0):** Secure account creation, sign-in, recovery and session termination. Recovery must not reveal whether an arbitrary account exists.
- **FR-ACC-002 (P0):** Players can access, correct and delete eligible personal data.
- **FR-ACC-003 (P1):** Players create a fictional character without public real-identity disclosure.
- **FR-ACC-004 (P1):** Players configure language, accessibility, privacy, communication and notifications.

## World and persistence
- **FR-WLD-001 (P0):** Persist player-owned and shared institutional state across sessions.
- **FR-WLD-002 (P0):** Validate consequential state changes server-side.
- **FR-WLD-003 (P1):** Discover locations, services, people and activities accessibly.
- **FR-WLD-004 (P1):** Support solo and social participation without forcing public interaction.
- **FR-WLD-005 (P2):** Community projects support proposals, contributions, milestones and transparent outcomes.

## Learning, work and care
- **FR-LRN-001 (P1):** Learning activities state objectives, provide accessible instruction, practice and useful feedback.
- **FR-LRN-002 (P1):** Skill records describe capabilities, never human worth.
- **FR-WRK-001 (P1):** Work listings disclose expectations, prerequisites, compensation and conditions.
- **FR-WRK-002 (P1):** Players can decline, leave or change work without punitive loss of unrelated progress.
- **FR-WRK-003 (P2):** Businesses manage products, staffing, orders, service quality and accounts.
- **FR-CARE-001 (P1):** Care and community support count as contributions without exposing recipients.

## Economy and assets
- **FR-ECO-001 (P0):** Currency issuance, transfers and balances use a documented authoritative ledger.
- **FR-ECO-002 (P0):** Prevent unauthorised balance creation, double spending and silent transaction alteration.
- **FR-ECO-003 (P1):** Show transaction history, fees and terms before confirmation.
- **FR-ECO-004 (P1):** Publish and enforce asset ownership and transfer rules.
- **FR-ECO-005 (P1):** Make public budgets and procurement auditable by authorised oversight.
- **FR-ECO-006 (P0):** No payment buys judicial outcomes, public office, moderation immunity or essential civic rights.

## Governance and justice
- **FR-GOV-001 (P0):** Rules are published, versioned, understandable and consistently enforced.
- **FR-GOV-002 (P0):** Consequential decisions provide notice, reasons and appeal, subject to narrow safety exceptions.
- **FR-GOV-003 (P1):** Civic proposals support consultation, response and status tracking.
- **FR-GOV-004 (P1):** Public roles have defined powers, terms, conflicts and oversight.
- **FR-GOV-005 (P1):** Separate investigation, adjudication and appeal where feasible.
- **FR-GOV-006 (P1):** Offer mediation only when voluntary, safe and appropriate.

## Safety and communication
- **FR-SAF-001 (P0):** Block, mute, report and leave are immediately available.
- **FR-SAF-002 (P0):** Moderation supports trained review, proportionate evidence handling and appeal.
- **FR-SAF-003 (P0):** Safety controls do not require confronting an alleged abuser.
- **FR-SAF-004 (P0):** Implement age safeguards after target age and jurisdictions are approved.
- **FR-SAF-005 (P1):** Support language preferences and label machine translation.

## Offline development and content
- **FR-RWD-001 (P0):** Offline activities are optional, safe and completable without proof.
- **FR-RWD-002 (P0):** Never require photos, precise location, identity documents or third-party verification.
- **FR-RWD-003 (P1):** Offline suggestions include alternatives and a skip option.
- **FR-RWD-004 (P1):** Never reward raw hours or punish breaks.
- **FR-CNT-001 (P1):** Support English, Persian, Arabic and Urdu from the information architecture onward.
- **FR-CNT-002 (P1):** Support RTL, typography, pluralisation and mixed-direction text.
- **FR-CNT-003 (P1):** Religious material identifies source type, attribution, translation and review status.
- **FR-CNT-004 (P1):** Distinguish fiction from factual, educational and religious content.

## Administration
- **FR-OPS-001 (P0):** Privileged actions require role authorisation and audit.
- **FR-OPS-002 (P0):** Administrators cannot silently alter financial or justice records.
- **FR-OPS-003 (P1):** Provide controlled incident, service-health and content-rollback tools.
- **FR-OPS-004 (P1):** Communicate policy changes with effective dates and history.

Every requirement needs an owner, rationale, dependencies, abuse/failure analysis, tests and release evidence.
