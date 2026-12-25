---
layout: default
title: System architecture
lang: en
dir: ltr
language_name: English
permalink: /architecture/system-architecture.html
---
# System architecture

## Logical layers
1. **Client experience:** game client, web documentation, accessibility and localisation.
2. **Edge/session:** connection management, authentication boundary, rate limits and session routing.
3. **Application domains:** people/households, learning, work, economy, world, infrastructure, civic institutions and safety.
4. **Shared platform:** identity, permissions, notifications, content, search, audit, moderation and configuration.
5. **Persistence/analytics:** domain stores, authoritative ledger, event history, backups and privacy-conscious aggregate metrics.
6. **Operations:** deployment, monitoring, incident response, support and disaster recovery.

## Domain boundaries
Each domain owns its rules and data. Cross-domain operations use documented contracts and explicit failure semantics. The economy ledger is authoritative for balances; profiles must not maintain editable shadow balances. Governance records should be separated from moderation case data where practical.

## State and consistency
Use strong consistency for balances, ownership transfers, permissions and consequential civic decisions. Other simulation state may use bounded eventual consistency if delays and conflict resolution are clear. Critical operations need idempotency, validation and audit.

## Deployment decisions
Choose engine, server language, database, messaging, hosting and regional topology only after measuring prototype requirements, team capability, cost, data residency and operational risk. Avoid microservices by default; start with the simplest architecture that preserves clear domain boundaries.

## Failure handling
Define retry limits, idempotency keys, dead-letter handling, compensating transactions, degraded modes and player-facing status. Essential services must not fail in ways that permanently destroy assets or civic records.

## Architecture decision records
Record each material decision with context, options, evidence, consequences, owner, date and review trigger.
