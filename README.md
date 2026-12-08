# Academic Revision Workflow

A human-in-the-loop workflow for revising existing academic documents with AI while preserving authorship, evidence and document integrity.

**Project lead and maintainer:** [ALEJ2311](https://github.com/ALEJ2311)

[Español](README.es.md) | [Methodology (ES)](docs/methodology.md) | [Case study (ES)](case-studies/001-ecuador-legal-research/README.md)

**Status:** v0.1.0 draft — proposed methodology, one anecdotal application and a tested prototype of automated checks. No independent effectiveness study or detector-evasion claims.

## Workflow

```mermaid
flowchart TD
 A[Original document and rubric] --> B[Diagnosis and protected elements]
 B --> C[Author approves revision plan]
 C --> D[Conservative contextual editing]
 D --> E[Integrity audit]
 E --> F{Checks and author review pass?}
 F -- No --> C
 F -- Yes --> G[Human or specialist feedback]
 G --> H{Changes required?}
 H -- Yes --> B
 H -- No --> I[Author-approved final version]
 I --> J[Record evidence and limitations]
```

## Quick start

1. Keep the original and private material outside the public repository. Check your institution's AI policy.
2. Select a workflow from `workflows/` and use the prompts in `prompts/`.
3. For an agent supporting Agent Skills, copy the chosen skill directory into its documented skill location. Otherwise attach or paste its instructions. See [platform setup](docs/platforms.md).
4. Produce an inventory, a diagnosis and a revision plan before changing text. Obtain author approval for substantive changes.
5. Edit a copy, audit it, and request human feedback. Record approvals, limitations and AI assistance as required.

## Local integrity prototype

Requires Python 3.10+ (standard library only).

```bash
python scripts/compare_documents.py original.docx revised.docx --output audit.json
python -m unittest discover -s tests -v
```

The script compares number tokens, quoted spans, structural counts, table text, selected XML parts and media hashes. Flags require review; passing checks do not establish semantic equivalence, citation validity or visual fidelity. The report contains counts/statuses, not original document text. Exit codes: 0 no differences in monitored features; 1 differences; 2 input/processing error.

## Scope and ethics

This is an editing and quality assurance workflow, not a ghostwriting service, plagiarism bypass or detector optimization method. Do not upload private papers, identifiers or unapproved feedback. Consult [ethical guidelines](docs/ethical-guidelines.md).

## Project layout

- `docs/`: method, architecture, ethics, setup and roadmap.
- `skills/`: original reusable instructions.
- `prompts/`, `workflows/`, `templates/`: implementation guides.
- `scripts/`, `tests/`: experimental integrity checks.
- `case-studies/`, `examples/`, `evaluations/`: evidence, fictional examples and evaluation design.

## Attribution

See [references](docs/references.md). No third-party skill code is bundled. License selection is pending maintainer approval; no open-source license is claimed yet.
