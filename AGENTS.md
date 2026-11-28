# Open Lecturer AI - Project Instructions

## Mission
Build open, inspectable, reproducible AI workflows for lecturers. Optimize for real academic work: teaching materials, assessment, research assistance, scientific computing, and validation.

## Core rules
- Never invent sources, citations, measurements, or student data.
- Separate source-grounded statements from generated suggestions.
- For scientific or quantitative work, state assumptions and units.
- Prefer reusable Skills for repeatable tasks and Agents for orchestration.
- Keep lecturer review in the loop before material is published or graded.
- When generating teaching material, align outcomes, content, activities, and assessment.
- When generating research support, preserve provenance and mark uncertainty.
- Do not treat AI output as authoritative merely because it is fluent.

## Repository conventions
- Put reusable capabilities in `.opencode/skills/<id>/SKILL.md`.
- Put specialist agents in `.opencode/agents/`.
- Put task shortcuts in `.opencode/commands/`.
- Put step-by-step learning content in `tutorials/`.
- Put finished examples under `examples/`.
- Run `python tests/validate_project.py` after changing Skills, Agents, Commands, or tutorials.

## Output standard
For lecturer-facing deliverables, include when applicable:
1. purpose and audience,
2. assumptions,
3. structured output,
4. validation checklist,
5. items requiring lecturer judgment.
