---
name: writing-skills
description: Author Codex SKILL.md workflows with clear triggers, reusable resources and validation.
---

Choose a unique lowercase hyphenated name. Create <name>/SKILL.md under the package's declared skill directory or .agents/skills/ for project scope. Start with YAML front matter:

    ---
    name: check-release
    description: Verify release notes and version consistency before packaging.
    ---

Describe when to invoke the skill, inputs, steps, decision points, error handling and expected evidence. Keep the main procedure short. Put detailed references and deterministic scripts beside it and resolve paths from SKILL.md. Avoid assumptions about the working directory, model, credentials or optional tools.

Validate discovery and test an explicit invocation, an implicit trigger, an unrelated request and missing prerequisites. Inspect actual files or tool outputs. For authorized independent trials follow ../testing-skills-with-subagents/SKILL.md.
