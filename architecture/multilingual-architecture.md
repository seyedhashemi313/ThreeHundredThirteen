---
layout: default
title: Multilingual architecture
lang: en
dir: ltr
language_name: English
permalink: /architecture/multilingual-architecture.html
---
# Multilingual architecture

## Supported languages
English (`en`, LTR), Persian (`fa`, RTL), Arabic (`ar`, RTL) and Urdu (`ur`, RTL) are first-class from the information architecture onward.

## Internationalisation
Store user-facing strings in locale resources, not business logic. Use locale-aware formatting for dates, numbers, currency display and plural rules. Store timestamps in a consistent machine format and render them for the selected locale.

## Bidirectional text
Set document direction explicitly. Use Unicode bidirectional isolation for embedded identifiers, URLs, numbers and mixed-script values. Test punctuation, parentheses, tables, code, forms and inline Latin terms in RTL contexts.

## Typography and accessibility
Select readable fonts with appropriate script coverage and fallback. Test shaping, diacritics, line height, font scaling and screen readers. Do not use visual order as the sole semantic order.

## Content workflow
Give each content item a stable ID, source language, translation status, reviewer, version and publication date. Mark incomplete translations. Religious content requires source and scholarly review; machine translation alone is insufficient.

## Quality assurance
Test critical flows in all four languages, including long labels, search, notifications, onboarding, moderation, forms, dates and errors. Include native-language reviewers before public release.
