# Open Lecturer AI

**Open Lecturer AI is an open-source toolkit for building inspectable AI workflows for lecturers.** It provides reusable Skills, Agents, slash commands, tutorials, and validation guidance that run inside [OpenCode Desktop](https://opencode.ai/desktop). It is a project template and learning resource, not a separate standalone chat application.

The repository is designed around academic work: teaching materials, assessment, research assistance, scientific computing, and validation. The AI can draft and analyze; lecturers remain responsible for checking sources, academic decisions, student privacy, grading, and publication.

## Use it in OpenCode Desktop on Windows

1. Install [OpenCode Desktop for Windows](https://opencode.ai/desktop) and connect a provider in the app. Supported choices include Claude models through Anthropic, OpenAI/GPT models, ChatGPT plan sign-in where currently supported, Gemini models through Google, and other providers. Access requirements vary: for example, OpenAI API access and ChatGPT plan sign-in are distinct options. See [Choosing a Model Provider](handbook/03-models-and-providers.md) for selection guidance. The provider/model you choose can affect cost, availability, and how prompts are handled; follow your institution's data rules.
2. Clone or download this repository, then open `D:\open-lecturer-ai` (or your chosen checkout folder) as a project in OpenCode Desktop.
3. Start a session in the project. Try `/create-diktat`, `/create-assignment`, or `/create-ppt-structure` and provide the course context and source materials needed for the task.
4. Review the proposed output and any changes before using or sharing them. For assignment solutions, keep instructor material separate from the student-facing brief.

OpenCode Desktop supports Windows and loads project configuration and instruction files from the opened project. See the official [Desktop](https://opencode.ai/desktop) and [configuration](https://opencode.ai/docs/config/) guides for current setup details. A terminal workflow is also possible, but it is optional; the tutorials below assume Desktop.

## Choose a working mode

Use the level of detail that matches your familiarity with AI tools and academic workflow design. You can move between these modes as your needs change.

| Mode | How to work | Best for |
| --- | --- | --- |
| **1. Use a ready-made command** | Run a command such as `/create-summary` and describe the task in ordinary language. Add audience, scope, source files, and constraints. | Getting a first useful draft with minimal setup. |
| **2. Guide the workflow** | Ask for a specific Skill such as `@data-analysis`, inspect its steps, and tell the assistant which steps or checks matter for your course. | Lecturers who want more control without editing project files. |
| **3. Adapt a reusable capability** | Edit a Skill, Agent, Command, or workflow in `.opencode/` and compare the resulting outputs. | Users comfortable adapting structured instructions. |
| **4. Build and validate a project workflow** | Add a new capability, example, and tutorial; run the project validator and review the change. | Contributors and technically confident lecturers developing reusable workflows. |

Start with the first mode. Move to the next when you want more control over sequence, output format, or validation. See [Start Here](handbook/00-start-here.md), [Skills and Agents](handbook/01-skills-and-agents.md), and [Choosing a Model Provider](handbook/03-models-and-providers.md).

## What you can build

- Lecture notes, diktat, and handouts
- Assignments, quizzes, and rubrics
- PowerPoint / slide narrative structures
- Literature reviews and paper summaries
- Reproducible data-analysis plans
- Scientific validation and reviewer workflows

## Learning path

`Academic task -> Prompt -> Skill -> Agent -> Workflow -> Validation -> Lecturer review`

## Repository map

- `.opencode/skills/` reusable academic capabilities
- `.opencode/agents/` specialist teaching and research agents
- `.opencode/commands/` convenient slash commands
- `tutorials/` step-by-step lessons with example outputs
- `workflows/` end-to-end recipes for lecturer tasks
- `examples/` realistic engineering-physics examples
- `handbook/` concepts and design guidance
- `docs/` academic quality and reproducibility guidance
- `tests/` lightweight project validators

## Reproducibility and review

AI output can vary with the model, provider, source material, and prompt. For work that should be reproducible, record the input boundary, workflow or Skill used, model/provider identifier when available, date, assumptions, and lecturer review. Use the [reproducibility guide](docs/reproducible-workflows.md) as a compact record template. Do not include confidential student or research data in a provider unless your institution permits it.

## Contributing

Contributions are welcome: Skills, Agents, tutorials, examples, datasets, validation checks, and translations. See [CONTRIBUTING.md](CONTRIBUTING.md). This is a starter project and is intended to be extended openly.
