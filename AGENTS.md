# Guidance for AI and automated contributors

## Project identity

Three Hundred Thirteen (313) is a proposal for a **persistent, lifelike, multiplayer game and shared virtual world**. The intended experience is a constructive life-simulation and civilization-building world in which people explore, learn, work, build homes and livelihoods, form families and communities, care for others, create businesses, participate in public services, and help shape fair institutions.

The destination is a game. The current repository phase is **research, requirements definition, systems architecture documentation, translation, traceability and review**. Do not treat this repository as a request to implement the game, choose an engine, build a prototype, deploy a playable product or make launch decisions.

## Start with the public project map

- Public website: https://seyedhashemi313.github.io/ThreeHundredThirteen/
- Guided introduction (English): https://seyedhashemi313.github.io/ThreeHundredThirteen/start-here/en.html
- Requirements index (English): https://seyedhashemi313.github.io/ThreeHundredThirteen/requirements/en/index.html
- Repository overview: [README.md](README.md)
- Functional requirements baseline: [requirements/en/03-functional-requirements.md](requirements/en/03-functional-requirements.md)
- Consultation protocol: [research/stakeholder-consultation/README.md](research/stakeholder-consultation/README.md)

## Product direction

Study selected strengths of existing experiences—such as open-world exploration, roleplay, player agency, social interaction, teamwork and shared multiplayer experiences—without copying every mechanic or judging their players. GTA roleplay and PUBG are reference points for specific design lessons, not the project's identity.

The proposed world's centre of gravity is learning, meaningful work, family and community life, caregiving, creativity, enterprise, public services, cooperation, justice and service.

The deeper aspiration is to invite people towards Allah and the Ahlulbayt (peace be upon them) through knowledge, love, good character, justice, mercy, trustworthiness, responsibility and service. Do not claim that gameplay guarantees spiritual growth. Never score or rank faith, sincerity, worship, sin or spiritual worth. Do not claim to represent the society of the reappearance or certify anyone as one of the actual 313 companions.

## Scope and safeguards

- Preserve human dignity, equal worth, choice, consent, accessibility, privacy and safety.
- Do not introduce coercive religious or offline tasks, proof of offline activity, spiritual leaderboards, streak penalties, FOMO or rewards for raw hours.
- Do not equate wealth, career, marriage, ability, visibility or virtual achievements with human worth.
- No pay-to-win advantages, loot boxes, gambling mechanics, or purchase of justice, public office or essential services.
- Protect minors and vulnerable people. Do not conduct direct research with minors without an approved age-appropriate safeguarding and research process.
- Religious material must distinguish Quran, hadith reports, tafsir, scholarly interpretation, contemporary rulings, community practice and fictional design. Do not invent narrations or present a design proposal as a religious ruling.
- Consultation is not endorsement. Never claim a consultation, approval, validation or institutional endorsement occurred unless the repository contains an accurate record.

## Multilingual requirements

English, Persian/Farsi, Arabic and Urdu are first-class languages:
- English: `en`, left-to-right
- Persian: `fa`, right-to-left
- Arabic: `ar`, right-to-left
- Urdu: `ur`, right-to-left

When changing visitor-facing content, navigation, requirements or project guidance, update all four language versions. Write naturally in each language rather than translating English word-for-word. Preserve requirement IDs and acceptance-criteria traceability across translations.

## Requirements quality

Requirements should be specific, testable and traceable. Preserve existing identifiers, priorities and acceptance criteria unless the task explicitly asks to revise them. Distinguish:
- religious obligations or rulings supported by qualified scholarship;
- expert advice or evidence-based findings;
- stakeholder experiences and preferences;
- project design proposals and assumptions.

Record unresolved decisions as open questions rather than silently inventing answers.

## Website and discoverability

The website is the normal entry point for visitors. Keep the guided start page, requirements index, language switching, breadcrumbs and navigation working. GitHub should be presented as an optional destination for source-code readers and contributors, not as the primary route for ordinary visitors.

Keep page titles, descriptions, semantic headings, canonical URLs, structured data and the root `llms.txt` aligned with the actual project scope and status. Never describe the game as playable or launched.

## Before completing a change

1. Inspect the existing files and relevant requirement dependencies.
2. Keep the change within the current documentation/research scope.
3. Update all affected language versions.
4. Check internal links, page paths, right-to-left rendering and navigation continuity.
5. Preserve requirement IDs and traceability.
6. Verify the changed files and the website build before claiming success.


## Public explanation and game-reference policy
- The four-language Why 313 pages are the long-form explanation of the project's motivation. The homepage should contain only a short highlight linking to the matching language page; do not turn the homepage into a manifesto.
- Treat existing games as research references for selected mechanics, not endorsements, complete role models, age recommendations or templates. For every example, state both the lesson being investigated and its boundary or limitation. Include creative, life-simulation, community, strategy, city-building, economic, engineering, science, roleplay and multiplayer examples where useful.
- Never frame GTA as an overall model for 313: any GTA roleplay reference is limited to open-world agency and emergent social roleplay, not its wider criminal setting or progression. Never frame PUBG as the purpose or model for 313: any reference is limited to team communication and coordination, not battle-royale combat.
- Do not claim that games automatically make players good or bad, or that a game alone can save a generation. Discuss design incentives, context, evidence, user agency and safeguards without shaming players.
- Explain the Twelver Shia inspiration respectfully and precisely. Do not label particular games or players as agents of Satan. Do not invent hadith, overstate religious evidence, claim to recreate the society of the Imam's reappearance, identify players as the actual 313 companions, or score faith, worship, sincerity, taqwa, sin or spiritual worth. Religious content requires exact sourcing and qualified Shia scholarly review.
- Every major Why 313 section should translate its argument into a concrete system requirement and link to the relevant requirements chapter. Keep the project's current status clear: research, consultation, requirements and architecture documentation—not game implementation.


## Visual design and visual-contributor policy
- Read [design/visual-language.md](design/visual-language.md) before creating or substantially changing website visuals.
- Treat visuals as explanations of documented requirements, proposed concepts or explicitly unresolved questions. Label their status; never depict a proposal as an implemented feature.
- Show 313 as one connected society: homes, education, work, care, enterprise, infrastructure, public services, culture, governance and justice should be related rather than isolated.
- Use purposeful editorial illustrations, accessible diagrams and clear chapter tiles. Avoid decorative stock imagery, visual clutter, repeated status badges and walls of cards with no explanatory hierarchy.
- Keep the homepage concise; the Why 313 page carries the long-form visual narrative; Start Here orients visitors; requirements indexes and chapters explain the blueprint.
- Maintain equivalent visual structure in English, Persian, Arabic and Urdu. Use logical CSS properties and test LTR and RTL layouts.
- Never put translatable labels into image pixels. Provide alt text for informative visuals, keyboard focus, sufficient contrast, reduced-motion support and mobile reflow.
- Do not use religious symbols or sacred text as generic decoration. Religious imagery and claims require careful context and qualified review.
- Before claiming the visual update is complete, verify the stylesheet URL and cache version, inspect the built page output, test all four languages at desktop and mobile widths, and confirm the deployment succeeded.
- A visual redesign does not authorise game implementation or change the project's documentation-first phase.
