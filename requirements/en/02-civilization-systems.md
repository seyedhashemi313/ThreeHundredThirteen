---
layout: default
title: "02 · Civilization systems"
lang: en
dir: ltr
language_name: English
permalink: /requirements/en/02-civilization-systems.html
---
# 02. Civilization systems catalogue

## 2.1 System model and catalogue rules

The civilization is a network of interdependent systems, not isolated minigames. Each system has actors, resources, rules, inputs, outputs, interfaces, failure modes and measures. Housing affects mobility, health, education, employment and household finances; infrastructure affects businesses, services and public trust.

The identifiers below are stable references for requirements, architecture and review. A system identifier names a domain of responsibility; it does not prescribe a software service, team, implementation boundary or release phase. The inventory is a baseline taxonomy, not a commitment to implement every capability at once.

Every system specification must identify: purpose and scope; actors and affected parties; authority and permissions; inputs, outputs and state changes; owned records and authoritative sources; dependencies and external interfaces; normal, alternative and exceptional workflows; failure and recovery behaviour; accessibility and language needs; abuse and misuse cases; audit and appeal routes; and measurable acceptance criteria.

## 2.2 People, identity and households

### SYS-ACC — Identity, accounts and player agency
- Fictional identity, account lifecycle, profile, preferences and privacy controls.
- Authentication, account recovery, consent, accessibility preferences and account closure.
- Character capabilities, interests and progression that never score spiritual or human worth.

### SYS-HH — Households, family and relationships
- Household creation, membership, shared living arrangements, responsibilities and resources.
- Consensual relationships, boundaries, separation, household changes and dispute handling.
- Life events, moves and transitions without coercive relationship mechanics.

### SYS-CARE — Caregiving and dependent support
- Child, elder and dependent care; respite, support networks and continuity of care.
- Recognition of unpaid care without forcing disclosure of real-world family circumstances.
- Safeguards against neglect, coercion, exploitation and discriminatory access.

## 2.3 Education, knowledge and culture

### SYS-EDU — Education and personal development
- Foundational learning; schools and institutions; higher and vocational education.
- Curriculum, reviewed learning content, formative assessment, credentials and progression.
- Libraries, research, mentorship, knowledge commons, language learning, arts, crafts, literature and cultural heritage.
- Multiple pathways and accommodations; no single prestige ladder as the measure of worth.

### SYS-CNT — Content, religion and localisation
- Content creation, editorial review, publication, versioning and withdrawal.
- Religious and cultural source provenance, translation, scholarly review and correction.
- English, Persian, Arabic and Urdu content parity; right-to-left and left-to-right presentation.

## 2.4 Work, professions and enterprise

### SYS-WRK — Work, professions and employment
- Career discovery, employment, fair contracts, vocational trades, professional services and apprenticeships.
- Cooperatives, labour protections, scheduling, leave, volunteering and work-life boundaries.
- Safeguards against exploitation and discrimination.

### SYS-BIZ — Businesses, production and trade
- Business formation, licensing where relevant, operations, inventory, staffing, quality and closure.
- Procurement, suppliers, production, service delivery, customer commitments and dispute handling.
- Cooperatives and varied ownership models.

## 2.5 Economy and material resources

### SYS-ECO — Economy, money and accounting
- Currency, authoritative ledger, payments, transaction history, pricing, markets and trade.
- Production, supply chains, logistics, banking abstractions and household finance.
- Public finance, budgets, procurement, taxation and fees.
- Resource accounting, scarcity, renewability, waste, fraud controls and financial literacy.
- No gambling, loot boxes, pay-to-win advantages or purchase of justice and essential public services.

## 2.6 Housing, infrastructure and environment

### SYS-HOU — Housing, land and built environment
- Housing stock, tenancy, ownership, land-use planning and neighbourhood development.
- Construction, materials, permits, safety, inspection and maintenance.
- Public spaces, walkability, accessibility and resilient neighbourhood design.

### SYS-INF — Utilities and public infrastructure
- Water, energy, sanitation, connectivity, communications and public works.
- Generation, distribution, service capacity, outages, maintenance and restoration.
- Transparent service eligibility, allocation and complaint handling.

### SYS-MOB — Mobility and transport
- Roads, streets, public transport, freight, delivery and accessible mobility.
- Transport access, route/service availability, safety, disruption and recovery.

### SYS-ENV — Environment and resilience
- Environmental stewardship, resource use, waste, recycling and pollution.
- Disaster preparedness, risk communication, response coordination and recovery.
- Long-term consequences represented transparently without pretending to be exact predictions.

## 2.7 Health, safety and care services

### SYS-HLT — Health and wellbeing services
- Healthcare access, clinics, referrals, service capacity and non-stigmatising public health education.
- Wellbeing support, disability accommodations, food security and sanitation.
- The simulation must not diagnose real people or present fictional services as real medical advice.

### SYS-SAFE — Safety and emergency response
- Emergency reporting, dispatch, incident coordination, protective services and recovery.
- Child protection, elder support, safeguarding and care networks.
- Proportionate intervention, due process, privacy and review of emergency actions.

## 2.8 Community, social life and communication

### SYS-COM — Community and social participation
- Community groups, proposals, public consultation, deliberation and voluntary contribution.
- Social spaces, clubs, events, recreation, sport and cultural participation.
- Reputation safeguards with context, privacy and appeal.

### SYS-COMM — Communication, consent and interpersonal safety
- Text and voice communication, translation, user controls, blocking and safe exit.
- Consent, boundaries, conflict prevention, de-escalation and reporting.
- Controls for unwanted contact and protection against harassment and coercion.

## 2.9 Governance, administration and justice

### SYS-GOV — Governance and public administration
- Elections and appointments, public administration, lawmaking and public consultation.
- Public information, budgets, procurement, conflicts of interest and anti-corruption.
- Limits on authority, transparency, accessibility and accountability.

### SYS-JUS — Justice, dispute resolution and oversight
- Courts, tribunals, mediation, appeals and independent oversight.
- Notice, evidence handling, impartial decision-making, reasoned outcomes and proportionate remedies.
- Separation of investigation, adjudication and appeal where practicable.

## 2.10 Platform stewardship, trust and real-world boundaries

### SYS-MOD — Moderation, safeguarding and anti-abuse
- Reporting, triage, moderation, appeals, anti-abuse and fraud mitigation.
- Moderator permissions, conflicts of interest, evidence access, audit and quality review.
- Age-appropriate safeguards once the target audience and age policy are formally decided.

### SYS-OPS — Operations and continuity
- Accounts administration, world persistence, service stewardship, observability and audit.
- Backups, continuity, incident response, content operations and change management.
- Operational roles, separation of duties and accountable decision records.

### SYS-PRIV — Privacy and data governance
- Data minimisation, purpose limitation, access controls, retention, correction and deletion.
- Sensitive-data handling, privacy notices, consent records and privacy incident response.
- No collection of proof, photographs, location or third-party verification for optional offline activities.

### SYS-RWD — Real-world activity and impact
- Optional learning, reflection, skill practice, household planning and safe community contribution.
- Voluntary participation, adaptation, skipping and private reflection.
- Evaluation of possible outcomes without coercion, surveillance, unverifiable claims or rewards for raw hours.

### SYS-X — Cross-system coordination
- Shared identity and permissions, authoritative records, transaction consistency and dispute routing.
- Dependencies, handoffs, service failures, compensation or rollback, and cross-domain audit.
- Conflict resolution when system rules or institutional decisions overlap.

## 2.11 System-wide invariants

1. Human dignity and basic access do not depend on wealth, career, marriage, ability, visibility or popularity.
2. Caregiving and unpaid contribution are meaningful; they must not be used to trap people in roles.
3. No system scores spiritual worth, religious rank, sincerity, faith, sin or moral purity.
4. Religious claims distinguish primary texts, hadith reports, tafsir, scholarly interpretation and fictional design; disputed claims require transparent qualification and qualified review.
5. Real-world activities remain voluntary, safe, practical and non-coercive. No proof uploads, location tracking or third-party verification are required.
6. Essential services, justice and public office cannot be purchased or made pay-to-win.
7. Users can understand material consequences, refuse, leave, appeal and seek help.
8. Personal data is minimised and protected; public visibility is never the default for sensitive information.

## 2.12 Catalogue governance

A system is not considered specified merely because it appears in this catalogue. Its requirements must be linked to stable system identifiers in the traceability matrix, and its detailed workflows must cover ordinary, alternative, failure, abuse and recovery cases. Any new system or boundary change must record its rationale, affected requirements, dependencies and review status.

See [the requirements traceability matrix](14-requirements-traceability.html) for the current mapping and coverage review.
