---
layout: default
title: "04 · Non-functional requirements"
lang: en
dir: ltr
language_name: English
permalink: /requirements/en/04-non-functional-requirements.html
---
# 04. Non-functional requirements

Numeric service targets remain provisional until platform, audience, budget and architecture are selected. Do not publish untested performance promises.

## Security and privacy
- **NFR-SEC-001 (P0):** Least privilege, secure defaults, privileged authentication and separation of duties.
- **NFR-SEC-002 (P0):** Encrypt sensitive data in transit and at rest using maintained standards.
- **NFR-SEC-003 (P0):** Threat-model identity, payments, moderation, voice, private messages, location and admin interfaces.
- **NFR-SEC-004 (P0):** Minimise personal data; define purpose, access, retention, deletion and incident procedures before collection.
- **NFR-SEC-005 (P0):** Keep secrets out of source control; use managed secret storage.
- **NFR-SEC-006 (P1):** Independent security review and penetration testing before launch and after major changes.

## Reliability and recovery
- **NFR-REL-001 (P0):** Critical state changes are atomic or have documented compensation.
- **NFR-REL-002 (P0):** Encrypt and access-control backups; regularly test restoration.
- **NFR-REL-003 (P1):** Degrade safely and communicate service status.
- **NFR-REL-004 (P1):** Approve recovery point/time objectives based on impact and operational capacity.

## Performance and scale
- **NFR-PER-001 (P1):** Establish latency, concurrency, loading and frame-rate budgets through representative prototypes.
- **NFR-PER-002 (P1):** Scale simulation by active regions and player density without corrupting shared state.
- **NFR-PER-003 (P2):** Gracefully support lower-bandwidth and lower-capability devices.
- **NFR-PER-004 (P2):** Test peak and adversarial loads, not only averages.

## Accessibility and inclusion
- **NFR-ACC-001 (P0):** Critical flows support keyboard/controller access and visible focus.
- **NFR-ACC-002 (P0):** Do not rely on colour, audio, fine motor precision or timed response alone.
- **NFR-ACC-003 (P1):** Support scalable text, captions, remappable controls and reduced motion.
- **NFR-ACC-004 (P1):** Test RTL, screen readers, contrast and language expansion with expert reviewers.

## Maintainability and fairness
- **NFR-MNT-001 (P1):** Document interfaces, ownership, dependencies and runbooks.
- **NFR-MNT-002 (P1):** Test permissions, economy invariants and abuse-prevention paths.
- **NFR-MNT-003 (P1):** Version and reversibly manage content/configuration.
- **NFR-FAR-001 (P0):** Consequential automated decisions are explainable, reviewable and appealable.
- **NFR-FAR-002 (P0):** Test exclusion across gender, disability, language, socioeconomic position and play style.
- **NFR-FAR-003 (P1):** Document simulated rules and probabilities sufficiently for player understanding.

## Operations and sustainability
- **NFR-OPS-001 (P0):** Define incident severity, escalation, communication and post-incident review.
- **NFR-OPS-002 (P1):** Monitor service health while minimising behavioural data.
- **NFR-OPS-003 (P1):** Estimate lifecycle cost, staffing and moderation burden before feature commitment.
- **NFR-OPS-004 (P2):** Evaluate energy use, hosting efficiency and maintainability.

Every NFR needs a test method, environment, owner and evidence record. Provisional targets must be labelled and reviewed after prototypes and audits.
