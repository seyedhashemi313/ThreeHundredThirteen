---
layout: default
title: Team review guide
lang: en
dir: ltr
language_name: English
description: A concise guide for reviewing the 313 project charter, civilization systems, game requirements, safeguards, Islamic foundations and open decisions.
permalink: /requirements/en/team-review-guide.html
---

# Team review guide — Three Hundred Thirteen (313)

**Purpose:** This guide helps reviewers prepare for a structured discussion of the 313 proposal. It is a summary for orientation, not an approved specification and not a substitute for the full requirements chapters.

## How to use this guide

Review the full requirements catalogue alongside this summary. The detailed English functional-requirements chapter is the reference for requirement identifiers; identifiers such as `FR-ACC-001` and system identifiers such as `SYS-EDU` remain unchanged in every language so that comments can be traced consistently.

The current functional baseline contains **163 unique requirement IDs across 23 families**. Each requirement should have a priority and a testable acceptance criterion. Translations are available in English, Persian, Arabic and Urdu, but they still require final comparison and human review by language and subject-matter specialists.

## Summary of the 14 core chapters

### 01 — Project charter, vision and governing principles
313 is a proposal for a persistent, lifelike multiplayer life-simulation and civilization-building game. The repository's current purpose is to define requirements and systems architecture, not to implement the game. The vision connects personal development, meaningful work, family and care, community cooperation, public services, accountable governance and justice. Human dignity, consent, due process, accessibility, privacy, safety, non-exploitation, religious integrity and language parity are foundational. The name 313 is Shia-inspired; it does not claim to identify or recreate the actual companions of Imam al-Mahdi (may Allah hasten his reappearance).

**Review questions:** Are the vision and boundaries clear? Are any essential principles or stakeholders missing?

### 02 — Civilization systems catalogue
The proposed society consists of connected systems rather than isolated activities: identity, households, relationships, caregiving, education, content and language, work, business, economy, housing, infrastructure, mobility, environment, health, safety, community, communication, governance, justice, moderation, operations, privacy and real-world impact. Each system needs a defined purpose, responsibilities, actors, permissions, data, dependencies, failure modes and abuse cases.

**Review questions:** Is any important area of social life missing? Are responsibilities duplicated or left unowned?

### 03 — Functional requirements
This chapter specifies expected behaviour: who may do what, with which permission and under what conditions; what changes as a result; and what happens when something fails or is appealed. The 163 requirement IDs are organised into 23 families. Priorities are P0 for essential safety and integrity, P1 for foundational capabilities, P2 for enhancements and P3 for conditional or exploratory items. Every requirement needs a reviewable acceptance criterion. Decisions remain open on areas such as target age, jurisdictions, health, emergency services, elections, banking and real-money payments.

**Review questions:** Are roles, permissions, normal and alternative flows, errors, appeals and acceptance criteria sufficiently clear? Use the full English chapter as the detailed reference for each ID.

### 04 — Non-functional requirements
This chapter covers qualities and constraints across the whole game: security, privacy, reliability, accessibility, performance, maintainability, transparency and operational responsibility. Numerical targets remain provisional until users, architecture, budget and platforms are known. Security should include least privilege, secure defaults, data protection, secrets management, threat modelling and independent review.

**Review questions:** Are quality requirements measurable or otherwise assessable? Are any numerical promises unsupported?

### 05 — User experience and accessibility
The experience should be understandable, welcoming and socially meaningful without pressuring people to return. Onboarding must be pausable, skippable and repeatable. People should be able to explore without joining voice chat, groups or public activities. Navigation, essential services, search, maps, help and safe exit should be clear. Screen-reader, keyboard, zoom, captions and cognitive accessibility must be considered.

**Review questions:** Can a new player, a person with a disability or someone using another language participate independently and safely?

### 06 — Gameplay and world simulation
Simulation should make cause and effect understandable enough to support meaningful cooperation without reducing human society to deterministic formulas. Activity loops should be flexible, not mandatory daily schedules. Essential services must not stop when a player is absent. World time, persistence, resources, needs and consequences must be fair and understandable.

**Review questions:** Could absence, family caregiving or a less competitive play style lead to unfair penalties?

### 07 — Economy and accounting
The simulated economy should make production, services, exchange, maintenance and public provision understandable without treating wealth as a measure of human worth. Before implementation, the currency unit, issuance authority, supply controls, fees, transaction reversals and inflation policy need explicit decisions. Financial records should be traceable; corrections should use compensating entries rather than erase history. Debt, default, insolvency, refunds and fraud need clear rules.

**Review questions:** Is the economy fair? Are currency issuance, debt, insolvency and financial disputes covered?

### 08 — Governance and justice
Governance defines how shared decisions are made and administered; justice protects people from arbitrary power. Before player-run government is enabled, a published charter should define rights, limits on authority, law changes, emergency powers and independent oversight. Civic participation is voluntary. Conflicts of interest, recusal, evidence, reasoned decisions, independent appeals and separation of powers need explicit rules.

**Review questions:** Could an office-holder or temporary majority remove fundamental rights? Is independent review and a meaningful appeal available?

### 09 — Education and personal development
Learning should be accessible, practical and intellectually honest, supporting academic, artistic, vocational, technical and self-directed pathways. Learning objectives, prerequisites, practice, feedback and assessment criteria should be clear. Assessment should show skill development; success in a simulation must not be presented as a real credential or professional licence.

**Review questions:** Are multiple pathways and opportunities to relearn available? Is confusion with real-world qualifications prevented?

### 10 — Safety, privacy and ethics
Safety is a precondition for any future release. Threats include harassment, grooming, stalking, doxxing, impersonation, fraud, coercion, discrimination, blackmail and abuse of moderator power. Blocking, muting, reporting, leaving an interaction and privacy controls must be immediate and accessible. Response processes need risk tiers, limited evidence retention, review and appeal. Age policy and child safeguarding must be decided before selecting a target audience.

**Review questions:** Are abuse scenarios and responsible responses adequately covered?

### 11 — Islamic foundations and source policy
The proposal draws on Shia ethical themes such as justice, service, responsibility, knowledge, mercy and hope in Imam al-Mahdi (may Allah hasten his reappearance). This does not authorise the project to issue religious rulings or claim to depict the exact society of the reappearance. No points, ranks or badges may measure piety, sincerity, worship, sin or spiritual worth. The Quran, hadith reports, tafsir, scholarly views, historical research and fictional design decisions must be distinguished. Religious claims need traceable sources and qualified Shia scholarly review.

**Review questions:** Are primary sources, report status, translation and scholarly interpretation distinguished from fictional design?

### 12 — Real-world impact and evaluation
Positive effects beyond the screen are hypotheses to evaluate, not proven outcomes. Any proposed offline activities must be voluntary, adaptable and require no completion report. Never require photographs, precise location, identity documents, biometric data or third-party verification to prove offline activity. Evaluation should be voluntary, data-minimising and proportionate to risk.

**Review questions:** Is real-world activity genuinely optional? Could any mechanism create unintended surveillance or coercion?

### 13 — Priorities and documentation roadmap
This roadmap tracks the maturity of documentation, not game implementation. Stages include identifying topics, cataloguing systems, defining requirements, traceability, review and ongoing maintenance. Every document should state its status. Being written does not mean approved; P0–P3 priority is separate from approval status.

**Review questions:** Are the deliverables and evidence needed to approve each chapter clear?

### 14 — Requirements traceability and coverage
This chapter connects functional-requirement families to civilization systems and exposes gaps. Current coverage at family level does not mean every individual requirement ID has been verified. Topics for continued review include privacy, communication controls, emergency response, cross-system transactions, separation of powers, economy, transfer of caregiving responsibility, language parity, religious-source integrity and accessibility.

**Review questions:** Does each requirement have an owning system, dependencies, permissions, failure path and test criterion? Does every system have requirements or a documented reason for deferral?

## Principles that must not be weakened

- Human dignity does not depend on wealth, profession, gender, ability or popularity.
- Caregiving and unpaid work are valuable contributions.
- Real-world activities are voluntary; photographic or location proof is prohibited.
- Scoring faith or spiritual worth is prohibited.
- Essential services, justice and public office cannot be bought.
- Privacy, safety, consent and accessibility are foundational requirements.
- The project is still defining its documentation; this guide does not authorise implementation.

## Decisions requiring explicit team discussion

1. What target age and child-safeguarding policy should apply?
2. Which countries and legal jurisdictions are in scope?
3. Should health, emergency services, elections, banking, credit or real-money payments be simulated at all?
4. What limits apply to player-run government, and who independently oversees it?
5. Which forms of communication between users are permitted, and what controls are needed?
6. What data is necessary, who controls it, and when is it retained or deleted?
7. Are priorities and acceptance criteria adequate?
8. Which religious claims require primary sources and qualified scholarly review?
9. Will translations receive human review for meaning, terminology and right-to-left layout?

## Recording feedback and approval

For every comment, record the chapter, system or requirement ID; the issue; rationale; impact; proposed change; and reviewer role. Status should be one of: proposed, under review, approved, deferred, rejected or superseded.

**Final approvals must be recorded separately:** charter approval, requirements approval, safety and privacy approval, religious review where applicable, translation approval and baseline approval. Silence or attendance at a meeting does not constitute approval.

## Reference links

[Full requirements catalogue](index.html) · [Functional requirements and all 163 IDs](03-functional-requirements.html) · [Requirements traceability](14-requirements-traceability.html)
