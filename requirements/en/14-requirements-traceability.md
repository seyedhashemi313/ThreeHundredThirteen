---
layout: default
title: "14 · Requirements traceability"
lang: en
dir: ltr
language_name: English
permalink: /requirements/en/14-requirements-traceability.html
---
# 14. Requirements traceability and coverage

## 14.1 Purpose

This matrix connects the functional requirements in Chapter 03 to the system catalogue in Chapter 02. It is a review instrument: it makes omissions, overloaded domains and cross-system dependencies visible. A mapping does not by itself prove that a requirement is sufficiently detailed or correctly designed.

The mapping uses stable requirement prefixes and system identifiers. If a requirement is moved, split, renamed or retired, update this matrix in the same documentation change.

## 14.2 Functional requirement to system mapping

| Functional requirement family | System identifier(s) | Coverage domain |
|---|---|---|
| FR-ACC | SYS-ACC, SYS-PRIV, SYS-OPS | Accounts, identity, permissions, consent, recovery and closure |
| FR-UX | SYS-ACC, SYS-COMM, SYS-PRIV | Onboarding, navigation, accessibility, user controls and safe exit |
| FR-WLD | SYS-OPS, SYS-X, SYS-PRIV | World continuity, time, shared spaces and persistence |
| FR-HH | SYS-HH, SYS-ACC, SYS-JUS | Household membership, relationships, boundaries and disputes |
| FR-CARE | SYS-CARE, SYS-HLT, SYS-SAFE, SYS-HH | Care networks, dependent support, continuity and safeguarding |
| FR-EDU | SYS-EDU, SYS-CNT, SYS-COM | Learning, institutions, knowledge, mentorship and culture |
| FR-WRK | SYS-WRK, SYS-EDU, SYS-JUS | Employment, contracts, skills, labour protections and disputes |
| FR-BIZ | SYS-BIZ, SYS-WRK, SYS-ECO, SYS-JUS | Business lifecycle, production, staffing, trade and commitments |
| FR-ECO | SYS-ECO, SYS-BIZ, SYS-GOV, SYS-PRIV | Currency, ledger, transactions, public finance, fraud and financial data |
| FR-HOU | SYS-HOU, SYS-INF, SYS-ECO, SYS-JUS | Housing, land, construction, tenancy, maintenance and disputes |
| FR-INF | SYS-INF, SYS-HOU, SYS-OPS, SYS-GOV | Utilities, service capacity, outages, maintenance and public works |
| FR-HLT | SYS-HLT, SYS-CARE, SYS-SAFE, SYS-PRIV | Healthcare access, wellbeing, emergency support and sensitive data |
| FR-MOB | SYS-MOB, SYS-INF, SYS-ENV | Transport, access, service availability and disruption |
| FR-ENV | SYS-ENV, SYS-INF, SYS-MOB, SYS-OPS | Environmental resources, waste, resilience and recovery |
| FR-COM | SYS-COM, SYS-COMM, SYS-CNT, SYS-MOD | Social participation, culture, communication and safe interaction |
| FR-GOV | SYS-GOV, SYS-ECO, SYS-OPS, SYS-PRIV | Public authority, administration, budgets, transparency and accountability |
| FR-JUS | SYS-JUS, SYS-GOV, SYS-MOD, SYS-PRIV | Courts, mediation, appeals, oversight, evidence and due process |
| FR-SOC | SYS-COM, SYS-COMM, SYS-CARE, SYS-MOD | Social spaces, participation, relationships, consent and safety |
| FR-MOD | SYS-MOD, SYS-SAFE, SYS-JUS, SYS-PRIV, SYS-OPS | Reports, moderation, safeguarding, appeals and anti-abuse |
| FR-CNT | SYS-CNT, SYS-EDU, SYS-PRIV, SYS-OPS | Content governance, religious/cultural review, languages and publication |
| FR-RWD | SYS-RWD, SYS-PRIV, SYS-EDU, SYS-COM | Voluntary offline activities, impact boundaries and evaluation |
| FR-OPS | SYS-OPS, SYS-PRIV, SYS-MOD, SYS-CNT | Administration, operations, audit, continuity and stewardship |
| FR-X | SYS-X and all affected domain systems | Cross-system handoffs, consistency, dependencies and recovery |

## 14.3 Coverage interpretation

The current Chapter 03 inventory contains 163 distinct functional requirement identifiers across 23 requirement families. The table above maps every family to one or more catalogue systems. This is family-level traceability, not yet a complete per-requirement verification record.

The catalogue deliberately includes systems that do not yet have a dedicated FR family, including:
- **SYS-SAFE:** emergency response and safeguarding capabilities are currently distributed across FR-CARE, FR-HLT and FR-MOD. A later review must decide whether this distribution is sufficiently explicit or whether a dedicated emergency-response family is warranted.
- **SYS-PRIV:** privacy and data-governance behaviour is distributed across account, economy, health, justice, moderation, content, real-world-impact and operations requirements. A dedicated privacy requirement family may be needed to make data-subject workflows and retention rules independently testable.
- **SYS-COMM:** communication, consent and interpersonal safety are partly represented in FR-SOC and moderation requirements. Confirm that blocking, muting, contact restrictions, evidence access, translation and safe exit are all individually testable.
- **SYS-X:** cross-system requirements exist, but each critical handoff still needs a named source system, receiving system, owner, failure behaviour and reconciliation rule.

## 14.4 Per-requirement verification standard

For each FR identifier, reviewers must be able to answer:
1. Which system owns the requirement, and which systems depend on it?
2. Who may initiate, approve, perform, view, change, reverse or appeal the action?
3. What is the precondition, normal workflow, resulting state and user-visible confirmation?
4. What alternative paths exist, including refusal, cancellation, timeout, unavailability and accessibility accommodation?
5. What happens when the action fails halfway through or conflicts with another action?
6. What records are created, who can see them, how long are they retained, and how can errors be corrected?
7. What abuse, coercion, discrimination, fraud or power-misuse cases must be prevented or remedied?
8. What acceptance test demonstrates the requirement, including a negative test where relevant?

A requirement that cannot be tested without subjective judgement must be rewritten, decomposed or paired with an explicit review procedure.

## 14.5 Current gap register

| Gap ID | Area | Required follow-up | Status |
|---|---|---|---|
| GAP-TR-001 | Privacy | Consolidate access, correction, export, retention and deletion workflows into explicit, testable requirements. | Open |
| GAP-TR-002 | Communication | Verify blocking, muting, contact requests, language mediation, evidence handling and safe exit as separate behaviours. | Open |
| GAP-TR-003 | Emergency response | Specify report intake, triage, dispatch, escalation, false reports, service unavailability and post-incident review. | Open |
| GAP-TR-004 | Cross-system transactions | Define ownership, atomicity or compensation, idempotency, reconciliation and dispute handling for shared operations. | Open |
| GAP-TR-005 | Governance and justice | Verify separation of powers, conflicts of interest, recusal, evidence standards, public reasons and independent appeal. | Open |
| GAP-TR-006 | Economy | Verify issuance, monetary policy, insolvency, debt, defaults, refunds, fraud investigations and ledger correction. | Open |
| GAP-TR-007 | Household and care | Verify consent, separation, custody/dependent-care transitions, safeguarding and protection from coercive control. | Open |
| GAP-TR-008 | Multilingual parity | Verify every published page, navigation element, status, error, form, notification and accessibility label in all four languages. | Open |
| GAP-TR-009 | Content and religious sources | Verify provenance, source classification, translation review, correction, withdrawal and qualified scholarly review. | Open |
| GAP-TR-010 | Accessibility | Turn broad accessibility principles into testable keyboard, screen-reader, text scaling, captions and cognitive-access requirements. | Open |

## 14.6 Completion rule

The matrix is not complete until every active FR identifier has:
- an owning system and any dependent systems;
- a defined actor and permission model;
- normal, alternative, failure and recovery behaviour where applicable;
- a measurable acceptance criterion;
- relevant privacy, safety, accessibility and localisation considerations;
- a review status and change history.

System-level coverage must be checked in both directions: every functional requirement must map to a system, and every system in Chapter 02 must have requirements or a documented reason why its requirements are intentionally deferred or covered elsewhere.

## 14.7 Scope boundary

This document governs requirements traceability and editorial completeness only. It does not initiate or prescribe software implementation, game-engine selection, prototyping, deployment, monetisation, player recruitment or launch.
