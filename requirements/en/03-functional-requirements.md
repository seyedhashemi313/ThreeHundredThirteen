---
layout: default
title: "03 · Functional requirements"
lang: en
dir: ltr
language_name: English
permalink: /requirements/en/03-functional-requirements.html
---
# 03. Functional requirements

## 3.1 Purpose and interpretation

This document specifies **what the 313 experience and its institutions must enable, prohibit, record, explain and resolve**. It is a product and domain requirements document, not a software implementation plan. It does not prescribe an engine, programming language, database, hosting provider or delivery schedule.

A requirement is normative when it uses **shall**. Each requirement has a stable identifier and priority:

- **P0 — essential protection or integrity:** absence makes the relevant capability unacceptable.
- **P1 — foundational capability:** required for a coherent civilization experience.
- **P2 — extended capability:** valuable once the related domain is sufficiently specified.
- **P3 — conditional or exploratory:** requires research, stakeholder decision or further domain definition.

Priorities describe importance, not a promise of implementation order. Requirements that depend on unresolved decisions remain conditional and must not be treated as approved scope.

### Verification convention

Unless a requirement names a different method, its acceptance is verified through a documented scenario, inspection of the resulting user-visible behaviour and review of relevant records. A requirement is not complete merely because a control or screen exists: the stated outcome, permission boundary, exception path and user communication must all work.

## 3.2 Identity, accounts and player agency

- **FR-ACC-001 (P0) — Account access:** A person shall be able to create an account, authenticate, sign out and recover access through a documented process. *Acceptance:* successful, failed, interrupted and recovery scenarios produce clear outcomes without disclosing whether an unrelated account exists.
- **FR-ACC-002 (P0) — Account security controls:** A person shall be able to review and terminate active sessions and secure account recovery. *Acceptance:* a terminated session cannot continue to perform authenticated actions.
- **FR-ACC-003 (P0) — Personal data rights:** A person shall be able to view, correct and request deletion or export of eligible personal data, subject to clearly explained legal and safety exceptions. *Acceptance:* requests receive status, scope and outcome; retained exceptions are documented.
- **FR-ACC-004 (P1) — Fictional character:** A player shall be able to create and manage a fictional character without publishing their real-world identity. *Acceptance:* public-facing character information is separable from account and contact information.
- **FR-ACC-005 (P1) — Multiple character choices:** If multiple characters are permitted, the rules governing separation, transfer, shared assets and conflicts shall be disclosed before use. *Acceptance:* players can determine which identity and assets an action affects.
- **FR-ACC-006 (P1) — Preferences:** A player shall be able to configure language, accessibility, privacy, communication and notification preferences. *Acceptance:* settings persist and their effect is explained.
- **FR-ACC-007 (P1) — Agency and exit:** A player shall be able to pause, leave an activity, leave a group and stop participating without losing unrelated progress or being publicly shamed. *Acceptance:* exit paths are available from relevant contexts and do not impose hidden penalties.
- **FR-ACC-008 (P1) — Character change:** A player shall be able to revise eligible character attributes and change interests or career direction under published rules. *Acceptance:* the cost, waiting period, permanence and consequences of each restricted change are disclosed before confirmation.

## 3.3 Onboarding, navigation and world interaction

- **FR-UX-001 (P1) — Orientation:** New players shall receive an explanation of the project's purpose, fictional nature, core controls, safety controls and community rules. *Acceptance:* the introduction can be paused, skipped and revisited.
- **FR-UX-002 (P1) — Safe exploration:** Players shall be able to explore introductory activities without being forced into public voice, private messaging, group membership or irreversible choices. *Acceptance:* each of these forms of contact is separately optional.
- **FR-UX-003 (P1) — Discoverability:** Players shall be able to find locations, services, institutions, activities and help through more than one suitable navigation method. *Acceptance:* essential destinations can be found without relying solely on coordinates, colour or audio.
- **FR-UX-004 (P1) — Contextual information:** Before a consequential action, the experience shall identify the action, affected party or resource, known cost, relevant rule and whether it can be reversed. *Acceptance:* a player can review these details before confirmation.
- **FR-UX-005 (P1) — Action feedback:** The experience shall communicate whether an action succeeded, failed, is pending or requires attention. *Acceptance:* interrupted and rejected actions do not appear as completed.
- **FR-UX-006 (P2) — Search and discovery:** Players shall be able to search relevant public places, services, opportunities and published information with filters appropriate to the domain. *Acceptance:* results identify relevant limitations and do not expose private records.
- **FR-UX-007 (P2) — Personal organisation:** Players shall be able to save permitted destinations, activities or information for later reference. *Acceptance:* saved items remain private unless deliberately shared.

## 3.4 World continuity, time and shared spaces

- **FR-WLD-001 (P0) — Persistent state:** The experience shall preserve valid player, household, business, asset and institutional state across sessions. *Acceptance:* a player returning after sign-out sees the last confirmed state, subject to disclosed world rules.
- **FR-WLD-002 (P0) — Authoritative changes:** Consequential changes to balances, ownership, permissions, public decisions and records shall be validated against authoritative rules rather than accepted solely from a player's device. *Acceptance:* altered or replayed client requests cannot create an unauthorised outcome.
- **FR-WLD-003 (P0) — Conflict handling:** When simultaneous actions conflict over a shared resource, the experience shall apply a published resolution rule and communicate the outcome. *Acceptance:* the same defined conditions produce a consistent and auditable result.
- **FR-WLD-004 (P1) — World time:** The world shall disclose how time, schedules, deadlines and absence affect activities. *Acceptance:* players can understand time-sensitive consequences before committing.
- **FR-WLD-005 (P1) — Absence tolerance:** Essential services and shared institutions shall have continuity arrangements that do not depend on one player being online. *Acceptance:* a player's absence does not silently abandon critical duties or destroy shared records.
- **FR-WLD-006 (P1) — Shared spaces:** Players shall be able to access and use shared spaces under published access, capacity, conduct and maintenance rules. *Acceptance:* restrictions and reasons are visible to affected players.
- **FR-WLD-007 (P2) — Community projects:** Eligible participants shall be able to propose, join, contribute to and review community projects. *Acceptance:* project goals, authorised resources, milestones, contributors' permissions and outcomes are visible at appropriate privacy levels.

## 3.5 Households, relationships and caregiving

- **FR-HH-001 (P1) — Household formation:** Players shall be able to establish or join a household through an explicit, informed and revocable process. *Acceptance:* membership, shared responsibilities and any shared assets are clear before acceptance.
- **FR-HH-002 (P1) — Household governance:** Household members shall be able to define permitted shared decisions and resource permissions. *Acceptance:* no member receives control over another member's private account or personal data merely by joining a household.
- **FR-HH-003 (P1) — Relationship boundaries:** Players shall control whether and how other players may initiate contact, invitations or relationship-related interactions. *Acceptance:* consent can be declined or withdrawn without retaliation mechanics.
- **FR-HH-004 (P1) — Household transitions:** The experience shall support household departure, separation, relocation and other defined transitions with clear handling of shared property and responsibilities. *Acceptance:* parties can review proposed outcomes and use a dispute process where needed.
- **FR-CARE-001 (P1) — Care contributions:** The experience shall recognise caregiving, teaching, household maintenance and community support as meaningful contributions, including unpaid contributions. *Acceptance:* these activities are not treated as valueless solely because no wage is paid.
- **FR-CARE-002 (P0) — Recipient privacy:** Care records shall not expose a recipient's sensitive circumstances or identity beyond what is necessary and authorised. *Acceptance:* public profiles and leaderboards do not disclose private care relationships.
- **FR-CARE-003 (P1) — Care arrangements:** Where care is represented, participants shall be able to agree responsibilities, availability, handovers and requests for support. *Acceptance:* no participant is silently assigned an indefinite obligation.
- **FR-CARE-004 (P1) — No coercive care:** A player shall be able to decline or leave a care arrangement under published safeguarding rules. *Acceptance:* declining care does not trigger public humiliation or unrelated punishment.

## 3.6 Education, knowledge and personal development

- **FR-EDU-001 (P1) — Learning catalogue:** Players shall be able to discover learning pathways, subjects, institutions and learning activities with stated objectives and prerequisites. *Acceptance:* the player can identify what a pathway covers and what it does not certify.
- **FR-EDU-002 (P1) — Learning activity:** Each learning activity shall provide instruction, an opportunity to practise and feedback related to its stated objective. *Acceptance:* completion includes feedback or a clear explanation of why the activity could not be assessed.
- **FR-EDU-003 (P1) — Learner choice:** Players shall be able to choose, pause, resume or leave learning pathways. *Acceptance:* leaving one pathway does not erase unrelated learning records.
- **FR-EDU-004 (P1) — Skill records:** Skill records shall describe fictional capabilities, practice or demonstrated tasks without assigning a value to the person. *Acceptance:* no skill score is represented as a measure of human, moral or spiritual worth.
- **FR-EDU-005 (P1) — Assessment transparency:** Assessment criteria, allowed attempts, accommodations and consequences shall be disclosed. *Acceptance:* learners can understand feedback and request review of a disputed assessment.
- **FR-EDU-006 (P2) — Mentorship:** Players may opt into bounded mentorship arrangements with clear roles, expectations, communication controls and reporting routes. *Acceptance:* a participant can end the arrangement and report misuse.
- **FR-EDU-007 (P2) — Knowledge institutions:** Libraries, research groups and knowledge commons shall support discovery, attribution, permitted contribution and correction of published material. *Acceptance:* authorship and source information are retained.
- **FR-EDU-008 (P1) — Credential boundaries:** Fictional achievements shall be clearly distinguished from accredited qualifications, professional licences and real-world authorisations. *Acceptance:* no in-world credential is presented as an external qualification without documented authorisation.
- **FR-EDU-009 (P1) — Offline learning suggestions:** Optional real-world learning suggestions shall be adaptable, skippable and completable without evidence submission. *Acceptance:* no photograph, location, identity document or third-party confirmation is requested.

## 3.7 Work, professions and employment

- **FR-WRK-001 (P1) — Career discovery:** Players shall be able to explore professions, trades and service roles with clear descriptions of tasks, prerequisites and expected contribution. *Acceptance:* opportunity descriptions do not promise guaranteed income or status.
- **FR-WRK-002 (P1) — Work opportunity disclosure:** A work listing shall disclose duties, schedule, compensation, required skills, safety conditions, supervisor and exit terms before acceptance. *Acceptance:* the player can review the complete offer before agreeing.
- **FR-WRK-003 (P1) — Voluntary acceptance:** A player shall explicitly accept a work arrangement before duties are assigned. *Acceptance:* browsing or applying does not itself create an employment obligation.
- **FR-WRK-004 (P1) — Work changes:** Players shall be able to request leave, decline additional duties, resign or change roles under published rules. *Acceptance:* the outcome and any legitimate outstanding obligations are explained; unrelated progression is not confiscated.
- **FR-WRK-005 (P1) — Work records:** Workers and authorised employers shall be able to review relevant schedules, completed tasks, compensation and agreed terms. *Acceptance:* each party sees the records appropriate to their role.
- **FR-WRK-006 (P1) — Workplace concerns:** Workers shall have a confidential route to raise safety, harassment, non-payment or unfair-treatment concerns. *Acceptance:* reporting does not require confronting the person complained about.
- **FR-WRK-007 (P2) — Apprenticeship:** Apprenticeship arrangements shall define mentor responsibilities, learning objectives, supervision, duration and completion criteria. *Acceptance:* the learner can report unsafe or exploitative conditions.
- **FR-WRK-008 (P2) — Labour representation:** Where collective representation is supported, eligible workers shall be able to organise, communicate and submit proposals under transparent anti-retaliation rules. *Acceptance:* participation or non-participation does not silently alter unrelated access.

## 3.8 Businesses, production and trade

- **FR-BIZ-001 (P2) — Business formation:** Eligible players shall be able to establish or join a business under published formation, ownership and conduct rules. *Acceptance:* ownership shares, authority and liabilities are disclosed before formation.
- **FR-BIZ-002 (P2) — Business operations:** Authorised business members shall be able to manage offerings, inventory, staffing, orders, fulfilment and customer service. *Acceptance:* each action is limited to the member's assigned authority.
- **FR-BIZ-003 (P2) — Product and service information:** Listings shall disclose material attributes, price, availability, limitations and fulfilment terms. *Acceptance:* a customer can inspect terms before purchase or commitment.
- **FR-BIZ-004 (P2) — Orders and disputes:** Buyers and sellers shall be able to review order status, cancellations, refunds and dispute routes. *Acceptance:* the applicable rule and status are visible to both parties.
- **FR-BIZ-005 (P2) — Production chains:** Production activities shall identify relevant inputs, outputs, capacity constraints and waste or by-products. *Acceptance:* players can trace the basic requirements and outputs of a production activity.
- **FR-BIZ-006 (P2) — Supply and logistics:** Businesses shall be able to arrange storage, transport and delivery under disclosed capacity and responsibility rules. *Acceptance:* failed or delayed fulfilment produces a status and resolution path.
- **FR-BIZ-007 (P2) — Cooperatives:** The experience shall support cooperative ownership or shared enterprise where enabled, with documented decision rights and distribution rules. *Acceptance:* members can inspect the agreed governance and accounting rules.
- **FR-BIZ-008 (P1) — Anti-exploitation:** Business mechanics shall not require unpaid labour, indefinite availability or unsafe work as a condition of ordinary participation. *Acceptance:* duties and schedules are bounded and disclosed.

## 3.9 Economy, money and accounting

- **FR-ECO-001 (P0) — Currency definition:** Each simulated currency shall have a published unit, permitted uses, issuance authority and rules for conversion, expiry or withdrawal. *Acceptance:* players can find the current rules before using the currency.
- **FR-ECO-002 (P0) — Authoritative ledger:** All balance-affecting events shall be represented in an authoritative transaction record. *Acceptance:* displayed balances reconcile to recorded transactions.
- **FR-ECO-003 (P0) — Transaction integrity:** The economy shall prevent unauthorised issuance, double spending and silent alteration of confirmed transactions. *Acceptance:* replayed, duplicated or unauthorised requests do not create extra value.
- **FR-ECO-004 (P0) — Corrections and reversals:** Incorrect transactions shall be corrected through a traceable reversal or compensating entry, not by erasing the original record. *Acceptance:* authorised reviewers can see the original event and correction.
- **FR-ECO-005 (P1) — Transaction confirmation:** Before confirming a transaction, a player shall see recipient, amount, currency, fees, relevant conditions and whether it is reversible. *Acceptance:* confirmation records the terms shown to the player.
- **FR-ECO-006 (P1) — Transaction history:** Players shall be able to review their own transaction history and relevant status. *Acceptance:* records identify date, amount, counterparty where appropriate, status and reason without disclosing unrelated private data.
- **FR-ECO-007 (P1) — Pricing and markets:** Buyers and sellers shall be able to view offered prices, fees and applicable market rules. *Acceptance:* no undisclosed fee is added after confirmation.
- **FR-ECO-008 (P1) — Asset ownership:** The experience shall maintain a clear record of ownership, co-ownership, permitted use, liens or restrictions where those concepts are supported. *Acceptance:* a player can determine who controls an asset and what limits apply.
- **FR-ECO-009 (P1) — Transfers:** Asset transfers shall require authority from the current rights-holder and shall disclose material consequences. *Acceptance:* an unauthorised transfer fails and the owner receives an understandable result.
- **FR-ECO-010 (P1) — Public finance:** Public budgets shall identify revenue sources, approved allocations, expenditure and remaining balances at an appropriate level of public disclosure. *Acceptance:* authorised oversight can reconcile approved budgets with expenditure.
- **FR-ECO-011 (P1) — Procurement:** Public procurement shall record the need, approval, selection rationale, contract, delivery and payment. *Acceptance:* authorised reviewers can trace the procurement from proposal to closure.
- **FR-ECO-012 (P1) — Taxes and fees:** Taxes and mandatory fees shall be published with their basis, rate, effective date, recipient and appeal route before collection. *Acceptance:* a payer can inspect the rule that produced a charge.
- **FR-ECO-013 (P0) — Protected civic rights:** No payment, donation, asset or financial status shall buy judicial outcomes, public office, election advantage, moderation immunity or essential civic rights. *Acceptance:* payment does not change eligibility or adjudication outcomes.
- **FR-ECO-014 (P0) — No gambling monetisation:** The project shall not sell loot boxes, gambling-like paid chance rewards or paid random outcomes. *Acceptance:* no purchase grants an undisclosed randomised advantage or prize.
- **FR-ECO-015 (P1) — Financial education:** Where financial concepts are taught, the experience shall distinguish simulation from real-world financial, legal or religious advice. *Acceptance:* educational content carries an explicit scope statement.
- **FR-ECO-016 (P1) — Economic oversight:** Authorised reviewers shall be able to inspect aggregate indicators of supply, concentration, inflation, fraud and essential-goods availability. *Acceptance:* access is role-limited and reports do not expose unnecessary personal data.

## 3.10 Housing, land and the built environment

- **FR-HOU-001 (P2) — Housing access:** Players shall be able to discover available housing options and their costs, conditions and access rules. *Acceptance:* material terms are visible before commitment.
- **FR-HOU-002 (P2) — Tenure and ownership:** Where renting, leasing or ownership is supported, the rights and obligations of each party shall be documented. *Acceptance:* the parties can review the agreement and its end conditions.
- **FR-HOU-003 (P2) — Construction and renovation:** Construction activities shall identify required permissions, materials, labour, safety constraints and completion conditions. *Acceptance:* a proposal cannot be represented as approved until required authorisation is recorded.
- **FR-HOU-004 (P2) — Maintenance:** Owners or responsible institutions shall be able to arrange maintenance and track reported defects. *Acceptance:* reports have status, responsible party and resolution record.
- **FR-HOU-005 (P2) — Land-use decisions:** Land-use proposals shall identify affected areas, intended use, relevant constraints and consultation requirements. *Acceptance:* affected participants can inspect the proposal before a decision.
- **FR-HOU-006 (P1) — Accessible public spaces:** Public-space planning shall represent accessibility and safe access as explicit requirements. *Acceptance:* review records show how accessibility needs were considered.

## 3.11 Utilities, infrastructure and public services

- **FR-INF-001 (P2) — Utility provision:** Where utilities are simulated, service areas, capacity, connection conditions, charges and outages shall be represented transparently. *Acceptance:* affected users can identify the service status and relevant provider.
- **FR-INF-002 (P2) — Infrastructure projects:** Public infrastructure projects shall have an approved scope, responsible authority, budget, milestones and maintenance owner. *Acceptance:* project status and material changes are published.
- **FR-INF-003 (P2) — Service requests:** Residents shall be able to submit and track eligible service or maintenance requests. *Acceptance:* each request receives a reference, status and responsible service category.
- **FR-INF-004 (P2) — Outage communication:** Affected users shall receive accessible information about known service interruptions and restoration updates. *Acceptance:* communications distinguish confirmed information from estimates.
- **FR-INF-005 (P2) — Continuity planning:** Essential services shall have fallback and handover arrangements for absence, disruption or institutional failure. *Acceptance:* the continuity owner and fallback procedure are documented.
- **FR-INF-006 (P2) — Public service standards:** Service institutions shall publish eligibility, service scope, expected process and complaint routes. *Acceptance:* users can determine whether a service is available to them and how to challenge an error.

## 3.12 Health, wellbeing and emergency response

- **FR-HLT-001 (P2) — Service discovery:** If health or care services are represented, players shall be able to discover service scope, access conditions and limitations. *Acceptance:* fictional services are not represented as real medical care.
- **FR-HLT-002 (P2) — Non-diagnostic wellbeing:** Wellbeing mechanics shall not diagnose real players or infer real-world health conditions. *Acceptance:* no player-facing or administrative feature labels a person with a real diagnosis based on gameplay.
- **FR-HLT-003 (P2) — Emergency coordination:** If emergency response is simulated, requests, dispatch, responder roles and closure shall follow documented rules. *Acceptance:* the status and responsible role are visible to authorised participants.
- **FR-HLT-004 (P0) — Emergency scope clarity:** Emergency scenarios shall be clearly fictional and shall not replace real emergency services or direct players to delay real-world help. *Acceptance:* relevant interfaces state the fictional scope.
- **FR-HLT-005 (P2) — Accessibility accommodations:** Service institutions shall support documented accommodation requests without unnecessary public disclosure. *Acceptance:* only authorised service personnel can access the information required to arrange the accommodation.

## 3.13 Mobility, environment and resilience

- **FR-MOB-001 (P2) — Mobility choices:** Players shall be able to discover and use available mobility options under published access, capacity and cost rules. *Acceptance:* the player can compare relevant options before committing.
- **FR-MOB-002 (P2) — Transport operations:** Where public transport is simulated, routes, stops, schedules, disruptions and accessibility information shall be available. *Acceptance:* route information reflects known service status.
- **FR-MOB-003 (P2) — Freight and delivery:** Freight activities shall identify consignor, recipient, cargo rules, custody and delivery status. *Acceptance:* authorised parties can trace a shipment's state.
- **FR-ENV-001 (P2) — Resource stewardship:** Resource systems shall show relevant consumption, replenishment, scarcity and waste consequences. *Acceptance:* players can identify the inputs and consequences represented by a resource activity.
- **FR-ENV-002 (P2) — Environmental projects:** Players shall be able to propose or join eligible conservation, repair, recycling or resilience projects. *Acceptance:* goals, permissions, resources and outcomes are recorded.
- **FR-ENV-003 (P2) — Disasters and recovery:** If disasters are simulated, preparedness, response, relief and recovery responsibilities shall be defined. *Acceptance:* the scenario includes accessible instructions and avoids targeting players through arbitrary or discriminatory rules.

## 3.14 Community, culture and social participation

- **FR-COM-001 (P1) — Groups and associations:** Players shall be able to discover, join and leave eligible groups under published membership rules. *Acceptance:* group purpose, leadership, conduct rules and exit conditions are visible.
- **FR-COM-002 (P1) — Events:** Organisers shall be able to publish event purpose, schedule, access requirements and conduct expectations. *Acceptance:* participants can review details and withdraw.
- **FR-COM-003 (P1) — Community proposals:** Eligible participants shall be able to submit proposals, discuss them under conduct rules and track the responsible institution's response. *Acceptance:* proposals show status, decision and rationale where disclosure is appropriate.
- **FR-COM-004 (P2) — Culture and recreation:** Cultural, artistic, literary and recreational activities shall support participation without requiring a single cultural identity or belief. *Acceptance:* access rules are explicit and discriminatory restrictions are not introduced without a documented, legitimate safety basis.
- **FR-COM-005 (P1) — Contribution visibility:** Players shall be able to choose whether eligible contributions are private, group-visible or public. *Acceptance:* private contributions are not made public by default.
- **FR-COM-006 (P1) — Reputation limits:** Any reputation feature shall use defined evidence, context, correction and appeal rules and shall not become a permanent public shaming mechanism. *Acceptance:* affected players can inspect and challenge consequential records.

## 3.15 Governance, public administration and justice

- **FR-GOV-001 (P0) — Published rules:** Applicable rules shall be accessible, versioned, dated and understandable. *Acceptance:* a player can identify the rule version relevant to a decision.
- **FR-GOV-002 (P0) — Authority definition:** Every public role shall have a documented mandate, powers, limits, term, conflict rules and oversight route. *Acceptance:* no role can exercise an undocumented power.
- **FR-GOV-003 (P1) — Civic proposals:** Eligible players shall be able to submit, support, discuss and track civic proposals. *Acceptance:* proposal status and decision process are visible.
- **FR-GOV-004 (P1) — Public consultation:** Institutions shall be able to publish consultations, receive contributions and explain how feedback was considered. *Acceptance:* a consultation has a stated scope, period and outcome summary.
- **FR-GOV-005 (P1) — Elections or appointments:** If civic selection processes are enabled, eligibility, nomination, voting or selection, counting, conflicts, challenge and result publication shall be governed by published procedures. *Acceptance:* the process can be independently checked under its stated rules.
- **FR-GOV-006 (P0) — Separation of powers:** The experience shall not allow one actor to exercise unchecked control over rulemaking, adjudication, public funds and moderation. *Acceptance:* authority maps and permission tests demonstrate separation or documented compensating oversight.
- **FR-GOV-007 (P1) — Public administration:** Institutions shall be able to receive applications, assess eligibility, issue decisions and communicate reasons under published procedures. *Acceptance:* applicants can track status and challenge errors.
- **FR-JUS-001 (P0) — Complaint intake:** A person shall be able to submit a complaint or dispute through a documented channel without having to confront the other party. *Acceptance:* receipt is acknowledged and sensitive information is access-controlled.
- **FR-JUS-002 (P0) — Notice and response:** Before a consequential adverse decision, the affected person shall receive notice and a meaningful opportunity to respond, except for narrowly defined temporary safety measures. *Acceptance:* the case record shows notice, response opportunity or the reason for an exception.
- **FR-JUS-003 (P0) — Impartial review:** Disputes shall be assigned to a reviewer without a relevant undisclosed conflict of interest. *Acceptance:* conflicts can be declared and reassignment requested.
- **FR-JUS-004 (P0) — Evidence and reasons:** Consequential decisions shall identify the applicable rule, relevant evidence considered and reasons for the outcome, subject to necessary privacy and safety redactions. *Acceptance:* the affected party receives an intelligible explanation.
- **FR-JUS-005 (P0) — Appeal:** A person affected by a consequential decision shall have access to an independent or higher-level review where appropriate. *Acceptance:* appeal eligibility, process and outcome are recorded and communicated.
- **FR-JUS-006 (P1) — Voluntary mediation:** Mediation shall be offered only where appropriate, safe and voluntary. *Acceptance:* refusal does not prejudice adjudication or access to unrelated services.
- **FR-JUS-007 (P0) — Restorative safeguards:** No process shall force a harmed person to meet, forgive, disclose private information to or negotiate with an alleged abuser. *Acceptance:* safe alternatives are available.
- **FR-JUS-008 (P1) — Public accountability:** Public institutions shall publish appropriate aggregate decisions, budgets and performance information while protecting confidential case details. *Acceptance:* disclosures are reviewed for privacy before publication.

## 3.16 Communication, consent and player safety

- **FR-SOC-001 (P0) — Contact permissions:** Players shall control who may message, invite, follow, approach or join their activities, subject to clearly stated exceptions. *Acceptance:* permission settings are discoverable and effective.
- **FR-SOC-002 (P0) — Block and mute:** A player shall be able to block or mute another player through a readily available control. *Acceptance:* the blocked or muted person cannot bypass the configured interaction restriction through ordinary supported channels.
- **FR-SOC-003 (P0) — Report:** A player shall be able to report harmful conduct or content with an explanation of what information is submitted and what happens next. *Acceptance:* a report can be submitted without public confrontation.
- **FR-SOC-004 (P0) — Leave and disengage:** A player shall be able to leave a conversation, group, event or shared activity without needing the organiser's permission. *Acceptance:* exit controls work during ordinary and disrupted interactions.
- **FR-SOC-005 (P1) — Communication modes:** Where text, voice or other communication modes are provided, players shall be able to configure them separately. *Acceptance:* disabling one mode does not silently enable another.
- **FR-SOC-006 (P1) — Translation disclosure:** Machine-translated communication shall be identified as such and shall not be represented as a verified translation. *Acceptance:* users can see the source language and translation status where available.
- **FR-SOC-007 (P0) — Consent:** Consent to an interaction, invitation, sharing or relationship-related activity shall be specific to that context and revocable. *Acceptance:* consent to one activity does not imply consent to another.
- **FR-SOC-008 (P0) — No retaliation:** Reporting, blocking, declining contact or leaving an activity shall not trigger a system-sanctioned retaliation mechanic. *Acceptance:* the system does not disclose reporter identity to the reported person except where a defined process requires it and safeguards apply.

## 3.17 Moderation, safeguarding and appeals

- **FR-MOD-001 (P0) — Published conduct rules:** Community rules and prohibited conduct shall be accessible before social participation. *Acceptance:* rule versions and effective dates are available.
- **FR-MOD-002 (P0) — Case management:** Authorised moderators shall be able to receive, triage, document and resolve reports using role-limited case access. *Acceptance:* access and material case actions are logged.
- **FR-MOD-003 (P0) — Proportionate action:** Moderation actions shall be based on documented rules and proportionate to the substantiated conduct and risk. *Acceptance:* the case record identifies rule, evidence, action and rationale.
- **FR-MOD-004 (P0) — Review and appeal:** Players shall be able to request review of eligible moderation actions. *Acceptance:* the review is not decided solely by the original decision-maker where an independent reviewer is feasible.
- **FR-MOD-005 (P0) — Sensitive evidence:** Reports and evidence shall be visible only to authorised personnel with a legitimate case purpose. *Acceptance:* ordinary players and unrelated moderators cannot browse private case material.
- **FR-MOD-006 (P0) — Age safeguarding:** Before minors are admitted, the project shall define age-appropriate communication, supervision, reporting, escalation and applicable guardian processes. *Acceptance:* no minor-facing release occurs while these controls are undefined.
- **FR-MOD-007 (P0) — Adult-minor contact:** If minors are in scope, the experience shall prevent or tightly constrain unsafe private adult-minor contact according to the approved safeguarding policy. *Acceptance:* test accounts cannot bypass the approved restrictions through standard features.
- **FR-MOD-008 (P1) — Automation limits:** Automated tools may assist triage or identify patterns but shall not be the sole decision-maker for high-impact sanctions. *Acceptance:* a human review path exists and is recorded.
- **FR-MOD-009 (P1) — Moderator accountability:** Moderator permissions, conflicts, actions and access to sensitive information shall be reviewable by authorised oversight. *Acceptance:* privileged actions have an attributable audit record.

## 3.18 Content, religion, language and localisation

- **FR-CNT-001 (P1) — Four first-class languages:** The information architecture shall support English (en), Persian (fa), Arabic (ar) and Urdu (ur) from the outset. *Acceptance:* users can select each language and reach its corresponding content area.
- **FR-CNT-002 (P1) — Directionality:** Persian, Arabic and Urdu experiences shall support right-to-left layout and mixed-direction text; English shall support left-to-right layout. *Acceptance:* navigation, punctuation, numbers, forms and embedded Latin text remain readable in each direction.
- **FR-CNT-003 (P1) — Translation status:** Content shall identify its source language, translation status and review status where relevant. *Acceptance:* incomplete or machine-translated material is not presented as fully reviewed.
- **FR-CNT-004 (P1) — Content provenance:** Educational, historical and factual content shall identify sources and distinguish evidence from interpretation. *Acceptance:* users can inspect relevant references and correction information.
- **FR-CNT-005 (P0) — Religious source classification:** Religious material shall distinguish Quran, hadith, tafsir, scholarly interpretation or ruling, historical research, project interpretation and fictional design. *Acceptance:* every substantive religious claim has a recorded source category and attribution or is labelled as an unverified proposal.
- **FR-CNT-006 (P0) — No fabricated authority:** The experience shall not invent hadith, falsely attribute statements or present fictional mechanics as religious rulings. *Acceptance:* content review rejects unsupported attribution and marks uncertainty.
- **FR-CNT-007 (P0) — No spiritual scoring:** The experience shall not score, rank or reward faith, sincerity, worship, taqwa, sin, spiritual purity or divine favour. *Acceptance:* no player-facing or administrative feature calculates or displays such a score.
- **FR-CNT-008 (P1) — Sacred figures and material:** Depictions or interactive use of sacred figures and sensitive religious material shall require a documented review and approval process before publication. *Acceptance:* unreviewed content is not published as approved.
- **FR-CNT-009 (P1) — Corrections:** Users and reviewers shall have a route to flag inaccurate, harmful or misattributed content. *Acceptance:* flags receive a status and resolved corrections retain version history.

## 3.19 Real-world activities and impact boundaries

- **FR-RWD-001 (P0) — Voluntary participation:** Any suggested real-world activity shall be optional and shall not be a condition for access, progression, status or essential services. *Acceptance:* skipping the activity has no punitive consequence.
- **FR-RWD-002 (P0) — No proof collection:** The experience shall not require photographs, precise location, identity documents, biometric data or third-party verification to prove offline activity. *Acceptance:* no completion flow requests or stores such evidence.
- **FR-RWD-003 (P1) — Safe alternatives:** Suggested activities shall include an appropriate alternative or an explicit option to skip where safety, ability, access or circumstance may vary. *Acceptance:* a player can decline without explanation.
- **FR-RWD-004 (P0) — No coercive engagement:** The experience shall not impose streak penalties, forced daily check-ins, FOMO countdowns, punitive absence decay or rewards based solely on raw hours. *Acceptance:* absence and breaks do not cause unrelated loss.
- **FR-RWD-005 (P1) — Impact feedback:** If the project evaluates real-world impact, participation shall be separately voluntary and informed. *Acceptance:* research consent is distinct from ordinary account or gameplay consent.
- **FR-RWD-006 (P0) — No spiritual or civic certification:** Participation shall not certify a player as spiritually superior, religiously qualified, a real-world professional or an actual companion of Imam al-Mahdi. *Acceptance:* no badge, title, public record or marketing claim makes such certification.

## 3.20 Administration, operations and project stewardship

- **FR-OPS-001 (P0) — Role-based administration:** Administrative capabilities shall be assigned by defined roles and least-privilege permissions. *Acceptance:* users without the required role cannot perform the action.
- **FR-OPS-002 (P0) — Privileged audit:** Consequential administrative actions shall record actor, time, action, affected record and reason. *Acceptance:* authorised auditors can inspect the record and ordinary users cannot alter it.
- **FR-OPS-003 (P0) — Separation of duties:** No administrator shall have unchecked ability to alter financial records, adjudicate their own case, suppress appeals and change audit history. *Acceptance:* permission tests demonstrate separation or independent oversight.
- **FR-OPS-004 (P1) — Policy publication:** Administrators shall be able to publish policy changes with version, effective date, summary and prior version. *Acceptance:* affected users can identify what changed and when it takes effect.
- **FR-OPS-005 (P1) — Incident coordination:** Authorised operators shall be able to record, assign, escalate and close operational or safety incidents. *Acceptance:* incident ownership, status and resolution are traceable.
- **FR-OPS-006 (P1) — Service notices:** Operators shall be able to publish accessible service notices and distinguish confirmed facts from estimates. *Acceptance:* notices have an owner, issue time and update or expiry status.
- **FR-OPS-007 (P1) — Content rollback:** Authorised content stewards shall be able to withdraw or restore a content version while preserving an audit history. *Acceptance:* a withdrawn version is no longer presented as current.
- **FR-OPS-008 (P1) — Continuity and recovery:** Operators shall have documented procedures to restore essential records and communicate material service disruption. *Acceptance:* recovery exercises produce recorded results and identified follow-up actions.
- **FR-OPS-009 (P1) — System ownership:** Each domain shall have an accountable owner responsible for rules, records, interfaces, user-facing explanations and unresolved issues. *Acceptance:* the system register identifies an owner or explicitly marks the domain unassigned.
- **FR-OPS-010 (P1) — Change traceability:** Material changes to requirements, rules and content shall have a reason, author, review status and version history. *Acceptance:* reviewers can compare the current version with its predecessor.

## 3.21 Cross-system interaction requirements

The following requirements apply when two or more domains exchange state. They prevent a feature from appearing correct in isolation while creating inconsistent outcomes elsewhere.

- **FR-X-001 (P0) — Named ownership:** Every shared data item shall have one authoritative owning domain. *Acceptance:* the domain register identifies the owner and permitted readers/writers.
- **FR-X-002 (P0) — Explicit exchange:** Cross-domain actions shall identify the initiating actor, affected domains, required permissions and expected outcome. *Acceptance:* an interaction can be traced from request to resulting domain records.
- **FR-X-003 (P0) — Partial failure:** If a multi-domain action cannot complete, the experience shall either complete it consistently or apply a documented reversal/compensation process. *Acceptance:* interruption tests do not leave unexplained partial transfers or obligations.
- **FR-X-004 (P1) — Dependency disclosure:** Where a service depends on another service, the responsible parties and relevant limitations shall be identifiable. *Acceptance:* a failure can be traced to an owning service and communicated to affected users.
- **FR-X-005 (P1) — Shared terminology:** Common concepts such as household, ownership, employment, public office, contribution and consent shall have consistent definitions across domains. *Acceptance:* the glossary records the approved meaning and any domain-specific variation.
- **FR-X-006 (P1) — Fair access:** Cross-system eligibility rules shall be documented and reviewed for unjustified exclusion. *Acceptance:* a player can understand an eligibility decision and access a correction or appeal route where appropriate.

## 3.22 Requirement governance and completion criteria

A functional requirement is **specified** only when it has:
1. A unique identifier and an unambiguous statement of required behaviour.
2. A priority and a rationale linked to the project charter or a documented stakeholder need.
3. Identified actors, permissions and affected domain(s).
4. Inputs, outputs, state changes and relevant business rules.
5. Normal, alternative, failure and abuse-related scenarios proportionate to its risk.
6. Dependencies and interfaces with other requirements.
7. A verifiable acceptance criterion and proposed verification method.
8. Privacy, safety, accessibility and localisation implications where relevant.
9. An accountable domain owner or an explicit unassigned status.
10. A status: proposed, under review, approved, deferred, rejected or superseded.

### Open decisions affecting functional scope

The following matters remain open and must be resolved through explicit requirements decisions rather than assumptions: target age and age bands; launch jurisdictions; whether health, emergency response, elections, banking, credit, real-money payments or external identity providers are represented; the legal and operational meaning of any public authority; and which forms of player-to-player communication are permitted. Requirements in these areas are conditional until the relevant decision and safety review are recorded.

### Scope boundary

This document describes required user-visible and institutional behaviour. It does not specify software architecture, technical implementation, production milestones or a game-development roadmap. Those are separate concerns and are not the objective of this requirements deliverable.
