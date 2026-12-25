---
layout: default
title: "15 · Team review and approval protocol"
lang: en
dir: ltr
language_name: English
permalink: /requirements/en/15-team-review-and-approval.html
---
# 15. Team review and approval protocol

## Purpose
This protocol defines how the 313 blueprint is reviewed, how comments are resolved and how an approved documentation baseline is recorded. It does not itself approve the project or authorise game implementation.

## Package submitted for review
The package comprises Chapters 01–14, the technology-neutral architecture and supporting governance, safety and research documents. The current English baseline contains 163 functional requirement identifiers across 23 families. The complete Chapters 01–14 requirements set is now translated into Persian, Arabic and Urdu. Chapter 03 retains all 163 functional requirement IDs across 23 families. These translations still require native-language and domain-expert review before final approval. The Persian, Arabic and Urdu team review guides are orientation summaries, not substitutes for the full technical chapters. Supporting architecture, governance, safety, research, systems, roadmap and community guides are also available in Persian, Arabic and Urdu. Official licence texts and source-code files remain in their authoritative formats.

## Review roles
The project owner coordinates the process and maintains the decision record. Domain specialists review relevant systems. Qualified Shia scholars review substantive religious claims. Safeguarding, privacy, security, accessibility and native-language reviewers examine their respective areas. Reviewers disclose conflicts of interest. No single reviewer is presumed competent to approve every domain.

## Review sequence
1. Confirm completeness, links, version and document status.
2. Review scope and open decisions.
3. Review the charter's foundational principles.
4. Review systems, workflows, actors, permissions, dependencies and exceptions.
5. Review safety, privacy, safeguarding and accessibility.
6. Verify religious sources and obtain qualified scholarly review where needed.
7. Review traceability, acceptance criteria and gaps.
8. Compare translations with the English source, preserving meaning, IDs, priorities and normative force.
9. Record each comment as accepted, modified, deferred, rejected with reasons, or requiring evidence.
10. Publish a versioned baseline decision with conditions and unresolved matters.

## Status definitions
- **Draft:** prepared but not submitted.
- **Under review:** submitted and awaiting input.
- **Changes requested:** material issues must be resolved.
- **Approved:** explicitly accepted for a stated scope and version.
- **Approved with conditions:** accepted subject to named conditions and closure evidence.
- **Deferred:** postponed with rationale and review trigger.
- **Rejected:** considered and not accepted, with rationale.
- **Superseded:** replaced by a later approved version.

A merge, green check, repository presence, silence or meeting attendance does not constitute approval.

## Decision record
For each material comment record: decision ID; date and document version/commit; chapter, system and requirement IDs; reviewer role; issue and evidence; impact on safety, privacy, accessibility, religious integrity and scope; disposition and resulting change; decision owner and approver; conditions, action owner and due date; verification evidence and closure status. Do not publish personal or sensitive reviewer information without consent.

## Separate approval gates

| Gate | Scope | Minimum evidence |
|---|---|---|
| A — Charter | Vision, scope, values and foundational principles | Recorded stakeholder decision and unresolved concerns |
| B — System model | Systems, boundaries, owners and dependencies | Domain review and consistency check |
| C — Requirements | Functional and non-functional baseline | Requirement review, acceptance criteria and traceability |
| D — Safety and privacy | Safeguarding, abuse prevention, privacy and accessibility | Risk review, mitigations, owners and residual-risk acceptance |
| E — Religious integrity | Religious claims and source policy | Qualified scholarly review and source record |
| F — Multilingual publication | Persian, Arabic and Urdu parity | Native-language review against English |
| G — Baseline acceptance | A named version of the review package | Consolidated decisions, conditions and authorised sign-off |

Approval of documentation is not permission to build, launch or operate a game.

## Decisions requiring explicit owner disposition
Record decisions on target age and child safeguarding; intended jurisdictions; whether health, emergency response, elections, banking, credit, real-money payments or external identity are represented; limits on player-run public authority; permitted communication; data purposes and retention; economic model; religious source review; and translation completeness.

## What approval means
Approval means authorised reviewers accept a specified document version for a stated review scope, subject to recorded conditions. It does not prove operational safety, legal compliance in every jurisdiction, technical feasibility, social benefit or implementation readiness. Those require separate evidence and later decisions.

## Version control and submission checklist
Every approval identifies an exact commit or version. Material changes reopen affected reviews. Before sending the package, confirm links and versions; state that it is a draft; identify English as the detailed reference and translated guides as summaries; assign reviewers by domain; set a response deadline; provide a single comment register; and ask reviewers to cite stable IDs and distinguish blocking issues from recommendations.
