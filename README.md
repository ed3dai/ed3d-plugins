# ed3d-plugins

This fork supports both Codex and Claude Code. The original author's notes and Claude Code guide follow the Codex instructions below.

## Install in Codex

From the root of this checkout, register the local marketplace and install the planning workflow. Tested with Codex CLI 0.180.0.

```sh
codex plugin marketplace add "$PWD"
codex plugin add ed3d-00-getting-started@ed3d-plugins
codex plugin add ed3d-plan-and-execute@ed3d-plugins
codex plugin list
```

Once this fork's default branch contains the marketplace, you can replace the first command with `codex plugin marketplace add Botono/ed3d-plugins`. Use one source per marketplace name. Keep the checkout available if you use a local source.

Start a new session and try `$getting-started` or `$starting-a-design-plan I want to add CSV export to the reports page`. Pass the resulting design file to `$starting-an-implementation-plan`, then give `$executing-an-implementation-plan` the absolute plan directory and working tree paths. Select the plugin-qualified skill if the same name is installed elsewhere.

Install optional plugins with `codex plugin add NAME@ed3d-plugins`.

| Name | What it adds |
| --- | --- |
| `ed3d-house-style` | Coding, testing and technical writing conventions |
| `ed3d-research-agents` | Codebase investigation and web research skills |
| `ed3d-basic-agents` | Delegation skills and a SessionStart reminder hook. Review the [script](plugins/ed3d-basic-agents/codex-hooks/handle.py) before trusting it. |
| `ed3d-playwright` | Browser skills and a [Playwright MCP server](plugins/ed3d-playwright/.mcp.json) that uses `npx` and allows all hosts |
| `ed3d-extending-codex` | Nine skills for developing Codex extensions and maintaining AGENTS.md |
| `ed3d-hook-agentsmd-reminder` | Suggests reviewing AGENTS.md after Git status, log or diff commands |
| `ed3d-hook-skill-reinforcement` | Reminds Codex to consider relevant skills when a prompt arrives |
| `ed3d-hook-security-hardening` | Checks shell commands for likely secret exposure and flags sensitive patch destinations |
| `ed3d-session-reflection` | Reviews selected local sessions and exports visible conversation text to Markdown |

### Codex hooks and session privacy

Use Python 3.10 or newer for the full suite. Review the `codex-hooks/` scripts and approve the hooks you want in Codex's `/hooks` interface. Installation alone does not establish trust. If you previously installed upstream packages, check for stale entries and duplicate hooks. The Codex versions of the extension guide and project reminder have distinct names. Run these commands to install both.

```sh
codex plugin add ed3d-extending-codex@ed3d-plugins
codex plugin add ed3d-hook-agentsmd-reminder@ed3d-plugins
```

Try `$writing-agents-md-files` or `$maintaining-project-context`. The [AGENTS.md guide](https://developers.openai.com/codex/guides/agents-md) explains how Codex discovers project instructions.

The security hook denies detected Bash commands, including patterns that would otherwise need an approval prompt. The [Codex hook reference](https://developers.openai.com/codex/hooks) documents the unsupported ask decision. The patch reminder runs after an edit. These heuristics can miss sensitive operations or flag legitimate commands. Keep normal sandbox and credential controls in place.

For session reflection use `$review-session`, `$review-recent-sessions` or `$export-session-as-markdown`. The startup hook supplies a transcript path when available. You can also specify a local Codex rollout JSONL file. Recent reviews default to five sessions started in the exact working directory under the active Codex home's sessions folder. Reviews send selected text to the model. The local exporter selects user and assistant message text, skips tool output and reasoning, masks common credentials and refuses to overwrite files. Inspect exports for sensitive data before sharing.

### How the two versions fit together

Codex reads [its own catalog](.agents/plugins/marketplace.json). Each source directory contains a `.codex-plugin/plugin.json`. Planning and getting started have isolated `codex/` roots to prevent automatic command imports. Other packages use explicit `codex-skills/` or `codex-hooks/` paths when their behavior differs. House style and Playwright share portable skills. Keep matching package versions aligned. Codex-only packages have their own release versions.

The planning skills pass files between stages. A design in `docs/design-plans/` defines acceptance cases such as `export.AC1.1`. Numbered files in `docs/implementation-plans/<design-name>/` carry those IDs into tasks. Execution records verification in `docs/test-plans/<design-name>.md`. The optional project files `.ed3d/design-plan-guidance.md` and `.ed3d/implementation-plan-guidance.md` customize planning.

Codex works locally by default. Delegation requires authorization and available tools. A local review is labeled self-review. For a separate review, use `$requesting-code-review` with the scope and base revision.

### Verify the Codex port

Run `python3 -B tests/codex_install.py` to install every plugin in a temporary home, check skill contents and verify hook discovery. Run `python3 -B tests/codex_runtime.py` for synthetic hook events and session export checks. Neither command requires a model turn.

The optional live test uses model quota and runs a small Python task in a temporary Git repository. Use a separate authenticated Codex home to avoid conflicts with an upstream marketplace of the same name. Run these commands in a fresh shell from this checkout.

```sh
export CODEX_HOME="$(mktemp -d "$HOME/ed3d-test.XXXXXXXX")"
codex login
codex plugin marketplace add "$PWD"
codex plugin add ed3d-plan-and-execute@ed3d-plugins
python3 -B tests/codex_workflow.py
```

The live test checks the design, phase file, test plan, failing and passing test runs, and preservation of unrelated work. It runs with subagents disabled. Close the shell to restore your usual Codex home. The test home contains login state, so remove that directory when finished.

## Original upstream README

---
## Hi! This repository is no longer maintained. I have moved away from Claude Code as a tool. I might not-so-humbly suggest [Polytoken](https://polytoken.dev), the harness I maintain, as a nice, happy, multi-provider harness for both coding and other tasks.

## Also, [I have a YouTube channel](https://www.youtube.com/@ed3dnet) where I talk about computery stuff and how to effectively use AI. Here's a sample.

[![IMAGE ALT TEXT](http://img.youtube.com/vi/q257UmHSP5E/0.jpg)](http://www.youtube.com/watch?v=q257UmHSP5E "Chasing big models is a curse. Fix your workflows instead.
")
---

This is my collection of plugins that I use on a day-to-day basis for getting stuff done with Claude Code. Most of these are development-oriented in some way or another, but also often end up being useful for other things. Product design, general research, accidentally becoming my homelab sysadmin—these are a lot of what I've learned so far and what I've found helpful.

The big stick in this repository is `ed3d-plan-and-execute`, which implements an "RPI" (research-plan-implement) loop that I think does a really good job of avoiding hallucination in the planning stages, adhering to high-level product requirements, avoiding drift between design planning and implementation planning, and reviewing the results such that you get out the other end not just what you asked for, but what you actually wanted.

**NOTE:** `ed3d-plugins` is generally a more stable marketplace. If you'd like to track changes as they happen a bit more aggressively, take a look at [`ed3d-plugins-testing`](https://github.com/ed3dai/ed3d-plugins-testing).

## Using `ed3d-plan-and-execute`
More in [the README for the plugin](plugins/ed3d-plan-and-execute/README.md), and it's worth skimming, but here's a quickstart:

```
Rough Idea
    │
    ▼
/start-design-plan  ──────► Design Document (committed to git)
    │
    ▼
/start-implementation-plan ──► Implementation Plan (phase files)
    │
    ▼
/execute-implementation-plan ──► Working Code (reviewed & committed)
```

**Customization:** Create `.ed3d/design-plan-guidance.md` and `.ed3d/implementation-plan-guidance.md` in your project to provide project-specific constraints, terminology, and standards. Run `/how-to-customize` for details.

## Plugins

| Plugin | Description |
|--------|-------------|
| **`ed3d-00-getting-started`** | Getting started guide and onboarding for ed3d-plugins. Run `/getting-started` to see this README. |
| **`ed3d-plan-and-execute`** | Planning and execution workflows for Claude Code. Feed it a decent-sized task and it'll help you get it done in a sustainable and thought-through way |
| **`ed3d-house-style`** | House style for software development; Very Opinionated |
| **`ed3d-basic-agents`** | Core agents for general-purpose tasks (haiku, sonnet, opus). Other plugins expect this to exist |
| **`ed3d-research-agents`** | Agents for research across multiple data sources (codebase, internet, combined); other plugins expect this to exist |
| **`ed3d-extending-claude`** | Knowledge skills for extending Claude Code: plugins, commands, agents, skills, hooks, MCP servers. Other plugins expect this to exist |
| **`ed3d-playwright`**| Playwright automation with subagents |
| **`ed3d-hook-skill-reinforcement`** | UserPromptSubmit hook that reinforces the need to activate skills—helps make sure skills actually get used. Requires `ed3d-extending-claude` to work |
| **`ed3d-hook-claudemd-reminder`** | PostToolUse hook that reminds to update CLAUDE.md before committing |
| **`ed3d-hook-security-hardening`** | PreToolUse and PostToolUse hooks that catch secrets leakage patterns |
| **`ed3d-session-reflection`** | EXPERIMENTAL. Session awareness and conversation review tooling. Requires `ed3d-extending-claude` |

## Installation

### Add the marketplace
```bash
/plugin marketplace add https://github.com/ed3dai/ed3d-plugins.git
```

### Install plugins
All plugins are available from the `ed3d-plugins` marketplace:
```bash
/plugin install ed3d-plan-and-execute@ed3d-plugins
/plugin install ed3d-house-style@ed3d-plugins
# ... etc
```

## Repository Structure

```
ed3d-plugins/
├── .claude-plugin/
│   └── marketplace.json
├── plugins/
│   ├── ed3d-00-getting-started/
│   ├── ed3d-plan-and-execute/
│   ├── ed3d-house-style/
│   ├── ed3d-basic-agents/
│   ├── ed3d-research-agents/
│   ├── ed3d-extending-claude/
│   ├── ed3d-playwright/
│   ├── ed3d-hook-skill-reinforcement/
│   ├── ed3d-hook-claudemd-reminder/
│   ├── ed3d-hook-security-hardening/
│   └── ed3d-session-reflection/
└── README.md
```

## Contributing
Issues and pull requests gratefully solicited, except `ed3d-house-style` is _my_ house style, and provided for reference, so I might not take contributions there. (You can make your own house-style plugin though and use that instead!)

## Attribution

`ed3d-plan-and-execute` and parts of `ed3d-extending-claude` are derived from [`obra/superpowers`](https://github.com/obra/superpowers) by Jesse Vincent. The original plugin has been folded, spindled, and mutilated extensively.

Some skills in `ed3d-house-style` are derived from `obra/superpowers` and others (`property-based-testing` is a big one) are derived from the [Trail of Bits Skills repository](https://github.com/trailofbits/skills).

## License

The original [obra/superpowers](https://github.com/obra/superpowers) code in this repository is licensed under the MIT License, copyright Jesse Vincent. See `plugins/ed3d-plan-and-execute/LICENSE.superpowers`.

All other content is licensed under the [Creative Commons Attribution-ShareAlike 4.0 International License](http://creativecommons.org/licenses/by-sa/4.0/).
