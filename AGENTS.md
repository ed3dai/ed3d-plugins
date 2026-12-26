# Working on ed3d plugins

This repository ships Codex and Claude Code packages side by side. Preserve the other client's behavior when changing one port.

## Codex packaging

- Start at `.agents/plugins/marketplace.json`. Each source path is relative to the repository root. Resolve the package's `.codex-plugin/plugin.json` and all runtime resources from that source directory.
- Getting started and planning use nested `codex/` roots to keep unrelated slash commands out of Codex discovery. Keep every runtime dependency within its installed package.
- Use shared skills for portable procedures. For Codex-specific guidance use `codex-skills/<name>/SKILL.md`, reference AGENTS.md and describe roles and tool requirements directly. Provide a local fallback when delegation is unavailable.
- Declare Codex hooks explicitly in the package manifest. Test matching and unrelated events with synthetic data. Keep credentials and transcript content out of diagnostics.
- When changing versions, keep matching package versions and the corresponding marketplace metadata aligned. Record release changes in CHANGELOG.md. Codex-only packages have independent versions.

## Verification

From the repository root, run `python3 -B tests/codex_install.py` for installation and discovery and `python3 -B tests/codex_runtime.py` for hook and transcript behavior. Use Python 3.10 or newer and the Codex CLI.

The optional `tests/codex_workflow.py` test uses model quota and expects the local planning plugin in an authenticated Codex home. See README.md for setup. Keep test installations separate from the user's configured marketplaces.
