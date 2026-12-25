---
layout: default
title: Data architecture
lang: en
dir: ltr
language_name: English
permalink: /architecture/data-architecture.html
---
# Data architecture

## Data domains
Identity/account; fictional character; household/relationships; skills/learning; work/business; assets/ledger; world state; civic records; safety/moderation cases; content/localisation; operational telemetry.

## Classification
Classify data as public, internal, confidential or highly restricted. Credentials, private communications, safety reports and sensitive personal data require strict access controls and limited retention. Public game-world information must not reveal real-world identity.

## Ownership and integrity
Every record has an owning domain and authoritative write path. Use stable identifiers, schema versions, timestamps and provenance. Financial and ownership records are append-only or corrected through auditable compensating events.

## Data minimisation
For each field document purpose, necessity, legal basis where applicable, access, retention, deletion and processors. Do not collect offline proof or precise player location. Avoid sensitive inference and secondary use.

## Lifecycle
Define collection, validation, storage, access, export, correction, retention, archival and deletion. Backups and derived datasets must follow deletion and retention policies where technically and legally required.

## Analytics and governance
Prefer aggregate, privacy-preserving metrics. Restrict event granularity and retention. Do not create spiritual, political or vulnerability profiles. Research participation is voluntary and separately consented. Maintain data inventory, data-flow diagrams, processing register, retention schedule, access review and incident response plan.
