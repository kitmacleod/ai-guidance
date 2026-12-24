# Changelog

This is the shared history of all seven guides, newest first. It shows how the guidance was made, from the first drafts in November 2026 to the short versions used now.

The guides began as six separate repositories, written with Microsoft 365 Copilot. In December 2026 they were reviewed, shortened and brought together here. Entries from the original repositories are copied word for word, with their original dates and version numbers. The short guides start again at 0.1.0, because they have not been tested on real work.

## Find a guide

| Guide | In this repository | Original versions |
|---|---|---|
| [Edit a report I have written](guides/edit-a-report/index.qmd) | [0.1.0](#edit-a-report-0.1.0) | Policy report editor: [0.1.0](#policy-report-editor-0.1.0) |
| [Review evidence on an environmental question](guides/review-evidence/index.qmd) | [0.1.0](#review-evidence-0.1.0) | Environmental evidence review: [4.0.2](#environmental-evidence-review-4.0.2), [4.0.1](#environmental-evidence-review-4.0.1), [4.0.0](#environmental-evidence-review-4.0.0), [3.0.0](#environmental-evidence-review-3.0.0), [2.0.0](#environmental-evidence-review-2.0.0), [1.0.0](#environmental-evidence-review-1.0.0) |
| [Analyse a policy question](guides/policy-question/index.qmd) | [0.1.0](#policy-question-0.1.0) | Policy evidence analyst: [0.2.0](#environmental-and-public-policy-evidence-analyst-0.2.0), [0.1.0](#environmental-and-public-policy-evidence-analyst-0.1.0) |
| [Assess an AI tool used in decisions](guides/assess-ai-tool/index.qmd) | [0.1.0](#assess-ai-tool-0.1.0) | Policy evidence analyst: [0.2.0](#environmental-and-public-policy-evidence-analyst-0.2.0), [0.1.0](#environmental-and-public-policy-evidence-analyst-0.1.0) |
| [Check a data analysis](guides/check-analysis/index.qmd) | [0.1.0](#check-analysis-0.1.0) | Senior data scientist: [0.2.0](#senior-data-scientist-0.2.0), [0.1.0-scope](#senior-data-scientist-0.1.0-scope) |
| [Design or review a data system](guides/design-data-system/index.qmd) | [0.1.0](#design-data-system-0.1.0) | Software architecture and data engineering: [1.0.0](#senior-software-architecture-and-data-engineering-1.0.0) |
| [Capture what an experienced colleague knows](guides/share-experience/index.qmd) | [0.1.0](#share-experience-0.1.0) | Expert knowledge sharing: [0.1.0](#expert-knowledge-sharing-0.1.0) |

## 24 December 2026

### Website and repository

- Brought the six original repositories together in one, with a website and Word, text and skill downloads.
- Changed the licence to CC BY 4.0. The original repositories use the MIT licence.
- Moved rules and environmental checks used by several guides into shared files.
- Added visitor statistics, with a notice and an opt-out.
- Added a visible scroll bar to the instruction boxes, which looked cut off without one.
- Added dark mode. The site follows your device's setting, and a switch in the menu bar changes it.
- Merged the seven guide changelogs and the six original ones into this file.

<a id="edit-a-report-0.1.0"></a>

### Edit a report I have written 0.1.0

First version in this repository. Not yet tested.

- Cut the instructions from 1,170 words to about 350.
- Cut fourteen task prompts to five, and the report brief to one page.
- Kept the central rule: experts write, AI edits.

**Replaces:** [policy-report-editor-AI-guidance](https://github.com/kitmacleod/policy-report-editor-AI-guidance) 0.1.0 (12 November 2026), which holds the longer original and its reasoning.

<a id="review-evidence-0.1.0"></a>

### Review evidence on an environmental question 0.1.0

First version in this repository. Not yet tested. The number restarts at 0.1.0 because the guide has not been tested on real reviews.

- Cut the main instructions from 1,231 words to about 380, with a quick look as the default.
- Merged eleven short method files into one page.
- Replaced tiers A, B and C with "quick look", "standard" and "high-stakes".
- Renamed three claim-ledger columns to match the vocabulary (`checking_method`, `date_checked`, `date_checked_source`).
- Dropped the coverage statement and provenance record, which repeated the status file and logs.

**Replaces:** [environmental-evidence-review-AI-guidance](https://github.com/kitmacleod/environmental-evidence-review-AI-guidance) 4.0.2 (28 November 2026).

<a id="policy-question-0.1.0"></a>

### Analyse a policy question 0.1.0

First version in this repository. Not yet tested.

- Cut the instructions from 2,035 words to about 450.
- Moved everything about judging AI systems into a separate guide, "Assess an AI tool".
- Changed the scope rule. The original stopped until six details were confirmed. This version states its assumptions and stops only if the decision or jurisdiction is unclear.

**Replaces:** [environmental-and-public-policy-evidence-analyst](https://github.com/kitmacleod/environmental-and-public-policy-evidence-analyst) 0.2.0 (9 November 2026), together with Assess an AI tool.

<a id="assess-ai-tool-0.1.0"></a>

### Assess an AI tool used in decisions 0.1.0

First version in this repository. Not yet tested.

- Made from the AI sections of the policy analyst instructions, cut to about 480 words.
- Added a clear verdict as the final output.
- Left out the original review prompt, which was written for one particular project.

**Replaces:** the AI parts of [environmental-and-public-policy-evidence-analyst](https://github.com/kitmacleod/environmental-and-public-policy-evidence-analyst) 0.2.0 (9 November 2026).

<a id="check-analysis-0.1.0"></a>

### Check a data analysis 0.1.0

First version in this repository. Not yet tested.

- Cut the instructions from 1,403 words to about 300.
- Removed the 2,195-word playbook, which was mostly standard practice.
- Removed the seven working modes.
- Moved environmental checks to a page shared with other guides.

**Replaces:** [senior-data-scientist-AI-guidance](https://github.com/kitmacleod/senior-data-scientist-AI-guidance) 0.2.0 (8 November 2026).

<a id="design-data-system-0.1.0"></a>

### Design or review a data system 0.1.0

First version in this repository. Not yet tested.

- Cut the instructions from 1,267 words to about 400.
- Cut the 3,588-word playbook to one page of templates.
- Removed the ten working modes.
- Moved environmental checks to a page shared with other guides.

**Replaces:** [senior-software-architecture-and-data-engineering-AI-guidance](https://github.com/kitmacleod/senior-software-architecture-and-data-engineering-AI-guidance) 1.0.0 (9 November 2026). The original drew on Addy Osmani's [agent-skills](https://github.com/addyosmani/agent-skills).

<a id="share-experience-0.1.0"></a>

### Capture what an experienced colleague knows 0.1.0

First version in this repository. Not yet tested.

- Cut the instructions from 9,433 characters to under a third of that, so they fit Copilot's 8,000-character limit for agents.
- Kept the one-question-at-a-time interview, the safeguards, the note format and the 15 tests.
- Removed the separate design, safeguard and deployment documents. The original repository still has them.

**Replaces:** [expert-knowledge-sharing-AI-guidance](https://github.com/kitmacleod/expert-knowledge-sharing-AI-guidance) 0.1.0 (8 November 2026).

### Last fixes to the original repositories

All six now point to the guides that replace them. Before that, four had fixes:

#### Senior data scientist

- Matched the version number in the README and instructions to the changelog (0.2.0).

#### Software architecture and data engineering

- Corrected the instructions file name in the README and playbook after it was renamed on 8 December 2026.
- Replaced the placeholder links in this changelog.
- Removed the open question about a licence. The repository uses the MIT licence.
- Made spelling consistent (authorisation).

#### Expert knowledge sharing

- Moved the package files to the top level, so the paths in the README work.
- Removed the inner README, which nearly repeated the main one.
- Removed the inner licence note, which said no licence was granted. The repository uses the MIT licence.
- Noted that the runtime instructions are over the 8,000-character limit for Agent Builder.

#### Policy evidence analyst

- Removed organisation-specific settings from the end of the review prompt, so that pasting the whole file no longer sets an audience.

### Plans left open in the original repositories

These were still listed as planned when the originals were replaced.

#### Policy report editor

- Examples showing suitable use with Microsoft Copilot and other assistants.
- A lightweight evaluation approach comparing AI-supported edits with expert editorial review.
- Optional organisation-specific style-guide and report-template integration.

#### Policy evidence analyst

- Test the instructions against representative UK and European environmental policy and operational decision-making tasks.
- Assess consistency across Microsoft Copilot and other supported AI systems.
- Refine the balance between concise synthesis and supporting evidence.
- Add worked examples or test cases covering water resources, biodiversity, land use and climate adaptation.
- Consider separating the current material into core instructions, a research playbook and task-specific prompt templates.

#### Software architecture and data engineering

- Validate the instructions against representative Copilot notebook tasks.
- Record product-specific constraints discovered during practical use.
- Consider lightweight templates for project brief, data contract, risk log, and decision log.

## 28 November 2026

From the original repository [environmental-evidence-review-AI-guidance](https://github.com/kitmacleod/environmental-evidence-review-AI-guidance).

<a id="environmental-evidence-review-4.0.2"></a>

### Environmental evidence review 4.0.2: Evidence Review Without Presumed Trust

#### Changed

- Replaced “Trusted Environmental Evidence Review” with “Environmental Evidence Review” across the package.
- Changed the UI display name to `Environmental Evidence Review`.
- Added an explicit experimental-development statement to `SKILL.md` and `README.md`.
- Reframed trustworthiness, transparency and traceability as aims requiring evidence from testing rather than established properties.
- Prohibited `trusted review` as an unsupported output label alongside `verified review`.

#### Added

- Repository-facing `README.md` covering purpose, workflow, tiers, evidence access depth, provenance, traceability, portability, limitations, versioning and contribution.

<a id="environmental-evidence-review-4.0.1"></a>

### Environmental evidence review 4.0.1: Complete Audit Trail

#### Fixed

- Completed cumulative history for versions 1.0.0 through 4.0.0.
- Aligned missing-value tokens, controlled vocabularies and templates.
- Added missing vocabulary terms and completed extraction/claim fields.
- Corrected worked-example provenance and clarified preservation claims.

#### Added

- `PACKAGE.md`, coverage statement and cross-file validation rules.

#### Changed

- Condensed `SKILL.md` and standardised coded values as lowercase kebab-case.

<a id="environmental-evidence-review-4.0.0"></a>

### Environmental evidence review 4.0.0: Proportionate, Observable and Portable Evidence Review

#### Added

- Tier A/B/C modes, persistent review state, access depth, provenance-honesty rules, critical-audit route, portability guidance, controlled vocabulary, worked examples and domain extensions.

#### Changed

- Narrowed triggering; separated product class, completeness and verification; removed the standalone “verified review” label.

<a id="environmental-evidence-review-3.0.0"></a>

### Environmental evidence review 3.0.0: From Evidence Search to Environmental Decision Traceability

#### Added

- S0–S6 workflow, heterogeneous environmental evidence modes, data-fitness and spatial-scale requirements, and portable evidence-management assets.

#### Changed

- Generalised scope from papers to environmental literature, data, models, observations and local knowledge.

<a id="environmental-evidence-review-2.0.0"></a>

### Environmental evidence review 2.0.0: Evidence Before Synthesis

#### Added

- Evidence gate, verified source inventory, mandatory evidence table, claim ledger, evidence families, quantitative extraction and grounding audit.

#### Changed

- Required verification and extraction before narrative drafting.

#### Removed

- Permission to treat model knowledge as reviewed evidence.

<a id="environmental-evidence-review-1.0.0"></a>

### Environmental evidence review 1.0.0: Initial Evidence Review Pilot

#### Added

- Rapid review, critical review and supplied-evidence synthesis modes with appraisal, uncertainty and output guidance.

## 12 November 2026

From the original repository [policy-report-editor-AI-guidance](https://github.com/kitmacleod/policy-report-editor-AI-guidance).

<a id="policy-report-editor-0.1.0"></a>

### Policy report editor 0.1.0

#### Added

- Initial reusable guidance for AI-supported editing of expert-authored science, technical and policy reports.
- `README.md` explaining the purpose, audience and three-layer model.
- `instructions.md` defining the senior-editor role, proportionate editing, evidential discipline, policy-audience writing and whole-report coherence checks.
- `report-brief.md` template covering audience, purpose, scope, evidence, core argument, terminology, recommendations and report architecture.
- `task-prompts.md` with prompts for minor edits, section reviews, multi-author harmonisation, recommendation review, summaries, conclusions, tables, coherence checks and final review.
- `CHANGELOG.md` to record the development of the guidance and its principal design decisions.

#### Design decisions

- Made **expert human authorship, AI-supported editing** the central principle.
- Positioned the AI as a senior editor and critical drafting partner, not the default primary author.
- Required the editor to preserve strong original wording and leave text unchanged where no material improvement is needed.
- Separated stable editorial behaviour from report-specific context and task-specific prompts.
- Preferred concrete descriptions of good policy and technical writing over the vague instruction to "sound less AI-generated".
- Included claim-strength calibration and evidence checking as editorial responsibilities, rather than treating the task as a style edit alone.
- Included whole-report coherence and multi-author harmonisation as first-class use cases.
- Kept the guidance suitable for Microsoft Copilot while avoiding unnecessary platform dependence.
- Did not require an agent for the core workflow. Agentic implementation is deferred until repeatable retrieval, governed workflows or organisational-scale automation justify it.

#### Naming

- Proposed repository name: `policy-report-editor-AI-guidance`.
- Proposed family pattern: `<role-or-purpose>-AI-guidance`, consistent with existing guidance repositories while allowing names to evolve independently.

#### Deferred

- Organisation-specific style guides and templates.
- Automated citation and factual-verification workflows.
- Agent architecture.
- Model-specific variants for different assistants.
- A formal evaluation rubric.

## 9 November 2026

<a id="environmental-and-public-policy-evidence-analyst-0.2.0"></a>

### Policy evidence analyst 0.2.0

From the original repository [environmental-and-public-policy-evidence-analyst](https://github.com/kitmacleod/environmental-and-public-policy-evidence-analyst).

#### Summary

Substantially revised the initial instructions and prompt following iterative critical review across Microsoft Copilot and an external model.

This version strengthens evidence appraisal, environmental applicability, operational decision support, AI evaluation, source verification, governance and user control over the analytical scope.

#### Added

##### Evidence and decision framework

- Added an explicit evidence-to-decision lifecycle covering data, information, evidence synthesis, interpretation, decisions, implementation, monitoring, evaluation and learning.
- Expanded the definition of relevant evidence to include research, monitoring, administrative and operational data, models, evaluations, practitioner experience, stakeholder knowledge, local and Indigenous knowledge, legal duties, public values and distributional effects.
- Added a requirement to distinguish evidence-informed analysis from advocacy.

##### Evidence appraisal

- Added claim-specific evidence appraisal rather than relying on a universal source hierarchy.
- Added distinctions between established findings, emerging evidence, documented but unevaluated practice, interpretation, projections and speculation.
- Added explicit treatment of conflicting evidence, uncertainty, transferability and evidence gaps.
- Added a requirement to distinguish:
    1. technical performance;
    2. workflow performance;
    3. user and organisational outcomes;
    4. decision quality;
    5. environmental and societal outcomes.
- Added consideration of human baselines, including disagreement among human analysts, expertise and workload.

##### Research and source verification

- Added separate searches for materially different research questions.
- Added a requirement to inspect primary sources behind important figures, evaluation results and consequential claims where available.
- Added explicit handling of sources available only through snippets, abstracts, press releases, aggregators or vendor material.
- Added citation chaining and targeted follow-up searches for claims central to the conclusion.
- Added visible annotated source-list requirements, including source type, date, primary or secondary status, supported claim and important limitation.
- Added a prohibition on presenting a secondary account as though the original source had been examined.
- Added an explicit distinction between targeted rapid reviews and systematic or comprehensive reviews.

##### AI taxonomy and maturity

- Added distinctions between generative AI, predictive machine learning, information extraction, retrieval-augmented generation, semantic search, knowledge graphs, digital twins, deterministic models, orchestrated workflows and agentic systems.
- Clarified that an API, tool interface or MCP server is not itself an agent.
- Added an AI maturity classification:
    - proposal;
    - prototype;
    - pilot or trial;
    - limited operational deployment;
    - established operational use.
- Added distinctions between independently measured, internally evaluated, estimated, projected and unsupported results.
- Added an agentic-system assessment covering autonomy, permissions, available tools, executable actions, approval points, stopping rules, fallback mechanisms, logging and accountability.
- Added a requirement to consider whether a simpler non-AI approach would be more reliable, transparent, maintainable or cost-effective.

##### AI-specific risks

- Added fabricated citations, unsupported statements, prompt sensitivity, non-determinism and model-version drift.
- Added retrieval failure, automation bias, data leakage, cybersecurity and prompt-injection risks.
- Added loss of provenance, weak reproducibility and optimisation of measurable proxies rather than intended outcomes.
- Added risks arising from exclusion of local, experiential and non-digitised knowledge.

##### Environmental evidence

- Added explicit checks for spatial and temporal autocorrelation, non-stationarity, changing baselines, rare events and ecological thresholds.
- Added monitoring sparsity, geographic and taxonomic bias, changing measurement methods, detection limits and quality-control flags.
- Added checks for scale mismatch, cumulative effects and multiple forms of uncertainty.

##### Operational decision-making

- Added a separate operational track for flood warnings, drought triggers, abstraction control, pollution response and land-management interventions.
- Added assessment of latency, decision frequency, false-positive and false-negative costs, uncertainty thresholds and error tolerance.
- Added human-in-the-loop and human-on-the-loop supervision, override, escalation, degraded operation, fallback, incident response and recovery.
- Required evaluation criteria to reflect the consequences of the specific decision rather than generic model-accuracy thresholds.

##### AI-ready data and knowledge

- Clarified that open, FAIR or API-accessible data is not automatically AI-ready.
- Added machine-readable structure, semantics, provenance, versioning, processing history, uncertainty, representativeness and data drift.
- Added licensing, intellectual property, secure access, permitted uses, stewardship, correction mechanisms and sustainable maintenance.
- Extended AI readiness beyond datasets to documents, models, ontologies, software and guidance.
- Made AI readiness dependent on fitness and validation for a defined use.

##### Jurisdiction and governance

- Added explicit consideration of England, Scotland, Wales, Northern Ireland and European contexts.
- Added checks for potentially applicable requirements, including:
    - the UK Algorithmic Transparency Recording Standard;
    - UK GDPR;
    - Environmental Information Regulations;
    - the Aarhus Convention;
    - public-law and consultation obligations;
    - the EU AI Act;
    - EU open-data and high-value dataset requirements;
    - intellectual-property, procurement, security, records-management and audit obligations.
- Added a requirement to establish applicability rather than assuming that every listed regime applies.
- Added a distinction between legislation, mandatory duties, standards, guidance and good practice.

##### Organisational and environmental sustainability

- Added procurement, interoperability, portability, vendor lock-in and digital sovereignty.
- Added organisational skills, supplier dependence, automation bias and professional deskilling.
- Added total operating costs, long-term funding and stewardship.
- Added consideration of AI-related energy, carbon and water use.

##### Recommendations and confidence

- Required recommendations to be labelled as analytical judgement rather than presented as established fact.
- Added requirements to connect recommendations to evidence, assumptions and trade-offs.
- Added a requirement to explain what evidence or circumstances could change an important recommendation.
- Added confidence statements for headline conclusions.
- Added explicit review limitations and evidence-gap reporting.

#### Changed

##### Scope control

- Replaced the previous instruction to adopt sensible defaults automatically.
- Made the following required user-controlled scope parameters:
    - decision, policy problem or research question;
    - intended users and audience;
    - jurisdiction;
    - timeframe and evidence cut-off;
    - domains, interventions and outcomes;
    - type of review or analysis.
- Required substantive work to pause when a required parameter is missing or materially ambiguous.
- Allowed sensible defaults or analyst-defined assumptions only when explicitly authorised by the user.
- Required user-specified scope and analyst-assumed scope to be distinguished.
- Added a short scope restatement before substantive research begins.

##### Length and proportionality

- Replaced a fixed one-page default with proportionate, audience-sensitive length.
- Separated the full working appraisal from the smaller set of attributes that should appear in a concise output.
- Required concise outputs to prioritise maturity, comparator, measured or projected result, principal limitation and decision relevance.
- Added a rule for handling conflict between length and coverage.
- Recommended supporting tables or annexes only where they add material value.

##### Recency

- Replaced an unconditional preference for recent sources with a balanced rule: prioritise recent evidence for changing technologies, policy and practice, while retaining older authoritative or foundational sources where relevant.

##### Exemplars

- Replaced the requirement to provide an example for every domain regardless of evidence quality.
- Required deliberate searching across all requested domains while permitting the response to state that no credible or adequately evaluated exemplar was found.
- Required examples to demonstrate an analytical point rather than form a catalogue of projects.

##### Cross-domain learning

- Strengthened the use of health and other comparator domains by requiring an explicit transferability assessment.
- Added decision type, causal structure, reference standards, data-generating process, spatial and temporal scale, reversibility of errors, and institutional and legal context as transferability criteria.

#### Removed

- Removed silent adoption of analyst-selected defaults for fundamental scope decisions.
- Removed the implication that source types can always be ranked using a single fixed hierarchy.
- Removed the assumption that technical model performance demonstrates better policy, operational or environmental outcomes.
- Removed the implication that every requested domain must be represented by an exemplar even when credible evidence is unavailable.
- Removed the treatment of interfaces such as APIs or MCP servers as inherently agentic.
- Removed the rigid expectation that the full analytical scope can always be represented responsibly on one page.

<a id="environmental-and-public-policy-evidence-analyst-0.1.0"></a>

### Policy evidence analyst 0.1.0

From the original repository [environmental-and-public-policy-evidence-analyst](https://github.com/kitmacleod/environmental-and-public-policy-evidence-analyst).

#### Summary

Created the initial coherent draft of reusable instructions and a custom prompt for reviewing the role of generative and agentic AI in environmental policy and operational decision-making.

#### Added

- Defined the role of a senior UK and European environmental and public-policy evidence specialist.
- Established an initial evidence hierarchy and preference for authoritative and primary sources.
- Added distinctions between demonstrated practice, emerging evidence, projections and speculation.
- Introduced the evidence-to-decision lifecycle.
- Added initial treatment of generative AI, retrieval-augmented generation, knowledge graphs, predictive models, digital twins and agentic systems.
- Added initial AI-ready data criteria extending beyond FAIR principles and basic API access.
- Added environmental considerations covering spatial and temporal effects, monitoring gaps, changing baselines and uncertainty.
- Added human oversight, accountability, transparency and contestability.
- Added an initial custom prompt covering water resources, biodiversity, land use, climate adaptation and lessons from health.
- Required concise, evidence-led writing with practical exemplars, citations and a review-limitations statement.

<a id="senior-software-architecture-and-data-engineering-1.0.0"></a>

### Software architecture and data engineering 1.0.0

From the original repository [senior-software-architecture-and-data-engineering-AI-guidance](https://github.com/kitmacleod/senior-software-architecture-and-data-engineering-AI-guidance).

#### Added

- Created `copilot-notebook-instructions.md` as a concise operating contract for Copilot notebook work in software architecture and data engineering.
- Defined ten working modes: Explore, Specify, Architect, Plan, Implement, Debug, Review, Verify, Simplify, and Ship.
- Added an explicit instruction hierarchy covering user requests, project-specific sources, notebook instructions, the engineering playbook, and general engineering practice.
- Added rules for distinguishing evidence, inference, assumptions, recommendations, and unresolved questions.
- Added safeguards against unsupported claims about APIs, source content, benchmark results, costs, compliance, testing, deployment, and production behaviour.
- Added proportionate application of engineering methods based on importance, risk, scale, maturity, team capacity, and reversibility.
- Added cross-cutting requirements for security, privacy, reliability, data integrity, provenance, interoperability, observability, maintainability, performance, cost, portability, and operational ownership.
- Added domain-specific considerations for geospatial and environmental data, including coordinate reference systems, spatial and temporal resolution, identifiers, uncertainty, and quality flags.
- Added response-format guidance and a final completion check for substantial work.
- Created `engineering-playbook.md` as the detailed companion reference.
- Added discovery and specification methods, including problem framing, requirements, acceptance criteria, and time-boxed uncertainty spikes.
- Added an architecture method covering views, decision drivers, option assessment, architecture fitness checks, and an Architecture Decision Record template.
- Added detailed data-engineering guidance covering ownership, systems of record, data contracts, pipeline design, storage layers, data quality, provenance, lineage, schema evolution, backfills, and corrections.
- Added geospatial and environmental data guidance covering geometry, time, units, measurement methods, uncertainty, provisional states, changing metadata, and evaluation of standards such as CF, OGC APIs, ISO 19115, and INSPIRE.
- Added API guidance for HTTP, OpenAPI, AsyncAPI, messaging, idempotency, ordering, replay, dead-letter handling, versioning, and deprecation.
- Added security and privacy guidance covering threat modelling, least privilege, workload identity, secrets, supply-chain risk, audit events, denial-of-service controls, and assurance language.
- Added reliability, resilience, observability, operational readiness, testing, verification, debugging, incident analysis, technical review, delivery planning, migration, compatibility, and release-readiness methods.
- Added reusable templates for ADRs, review findings, and outcome-oriented tasks.
- Added reusable prompts for architecture, data pipelines, technical review, implementation planning, uncertainty analysis, and release assessment.
- Added maintenance guidance for treating the playbook as a versioned engineering product.
- Added `README.md` documenting purpose, structure, notebook setup, working modes, principles, versioning, maintenance, and limitations.
- Added this `CHANGELOG.md` to establish a transparent version history.

#### Changed

- Adapted the lifecycle and quality principles from Addy Osmani's `agent-skills` approach into a Copilot notebook model rather than copying all skills into one persistent instruction block.
- Moved detailed specialist rules out of the notebook instructions and into the playbook to reduce instruction overload and improve selective application.
- Refined the earlier condensed instructions to make proportionality, evidence priority, conflict handling, simpler alternatives, and project-source precedence explicit.
- Strengthened data engineering from a general cross-cutting concern into a first-class discipline alongside software architecture.

#### Design decisions

- Adopted a two-artefact model: concise persistent instructions plus a detailed selectable playbook.
- Kept files at the repository root for the initial release to simplify review and use in Copilot notebooks.
- Set the initial version to `1.0.0` because the artefacts form a coherent and usable baseline.
- Used British English consistently.
- Avoided claiming that notebook instructions are guaranteed to be enforced or that Copilot can run, test, deploy, or inspect systems without appropriate tools and evidence.

## 8 November 2026

<a id="senior-data-scientist-0.2.0"></a>

### Senior data scientist 0.2.0

From the original repository [senior-data-scientist-AI-guidance](https://github.com/kitmacleod/senior-data-scientist-AI-guidance).

#### Added

- Created repository-ready `README.md` describing artefact roles, precedence, recommended use, working modes and versioning approach.
- Added initial `data-science-playbook.md`, organised around the analytical lifecycle and professional decision points rather than around languages alone.
- Added practical playbook guidance for problem framing, provenance, SQL/data preparation, EDA, inference, prediction/ML, causal questions, validation, languages, reproducibility, engineering, MLOps, communication, governance, LLM-assisted work and review assurance.

#### Changed

- Revised `senior-data-scientist-instructions.md` from v0.1.0 to v0.2.0.
- Strengthened the relationship between instructions and playbook: substantial analysis, design, review and engineering tasks now explicitly consult relevant playbook sections when available.
- Defined how the playbook should be used differently for Review, Design, Engineer and Explain work rather than treating it as passive background.
- Added requirements to explain material departures from playbook guidance and to revisit relevant sections as multi-stage work evolves.
- Kept the core instructions concise enough to remain an operating layer rather than duplicating the playbook.

<a id="senior-data-scientist-0.1.0-scope"></a>

### Senior data scientist 0.1.0-scope

From the original repository [senior-data-scientist-AI-guidance](https://github.com/kitmacleod/senior-data-scientist-AI-guidance).

#### Added

- Established the complete data-science lifecycle as the organising framework.
- Defined senior practice across problem, analytical, data, computational, validation, engineering, communication and professional judgement.
- Confirmed Python, R and SQL as first-class languages; added Julia, JavaScript/TypeScript and Go in differentiated roles.
- Added explicit LLM-assisted data-science guidance and seven working modes.
- Defined scope boundaries to prevent the guidance becoming an encyclopaedic statistics or software-engineering manual.

#### Earlier design decisions incorporated

- Independently compared the initial proposal with suggestions generated by Claude from the same task.
- Adopted evidence-led iteration from observed model failures, task modules, explicit honesty rules, comparative testing and a canonical version-controlled master.
- Modified rather than adopted blanket rules such as "answer/code first", "fail loudly" and random-seed-as-reproducibility.
- Added SQL as a first-class analytical language and clarified computation across SQL, Python and R.
- Deliberately oriented the reusable guidance to a broad audience rather than one user's personal tool preferences.

<a id="expert-knowledge-sharing-0.1.0"></a>

### Expert knowledge sharing 0.1.0

From the original repository [expert-knowledge-sharing-AI-guidance](https://github.com/kitmacleod/expert-knowledge-sharing-AI-guidance).

#### Added

- Initial reusable expert knowledge-sharing method.
- Microsoft 365 Copilot-first deployment design.
- Option B, Microsoft 365 Copilot Agent Builder, selected as the recommended participant-facing prototype.
- Option A, Copilot Notebook/Workspace custom instructions, retained as a fully supported lightweight deployment.
- Option C, Copilot Studio, documented as a possible later route rather than a v0.1 dependency.
- One self-contained runtime instruction artefact for Options A and B.
- Three adaptive starting conditions: colleague question, interdisciplinary context and open elicitation.
- Approximately eight-minute, one-topic session design.
- Voice-friendly one-question-at-a-time interaction.
- Participant review, attribution, provenance and uncertainty handling.
- Security, privacy, sensitivity and anti-impersonation safeguards.
- Initial interdisciplinary-knowledge hook.
- Knowledge-note template.
- Acceptance-test suite and fictional worked example.
- Release manifest to make runtime authority explicit.

#### Design decisions

- Adopted **slice, not harvest** as a core principle.
- Defined the target as experience-dependent knowledge another capable person would not readily derive from available documentation.
- Prioritised concrete experiences over abstract descriptions of expertise.
- Treated real colleague questions as a first-class elicitation route.
- Rejected “query the expert's mind” and digital-expert framing.
- Avoided mandatory confidence classification for every statement.
- Kept dedicated interdisciplinary elicitation outside v0.1 while allowing relevant disciplinary differences to surface.
- Kept the repository modular for maintainers but removed runtime dependence on folder traversal or “read everything first” behaviour.
- Chose one agent rather than a multi-agent architecture for the first prototype.
- Deferred Copilot Studio workflows, automatic retrieval and automatic publication until validated requirements emerge.

#### Status

Experimental. Intended for small-scale, opt-in testing rather than production knowledge-management deployment.
