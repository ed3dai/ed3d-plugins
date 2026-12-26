---
name: export-session-as-markdown
description: Export visible Codex conversation messages to a private local Markdown file.
---

Use a supplied local Codex rollout JSONL file or the current transcript path from the SessionStart hook. Ask for a path when unavailable. Resolve ../../scripts/codex_session.py relative to this SKILL.md. Invoke python3 with that script, --session and the input path, then --output and the destination. Quote paths. Default to session-transcript-YYYY-MM-DD.md in the requested working directory, adding a numeric suffix on collisions. Preserve existing files.

Verify the output exists and report its absolute path and size. The export excludes tool output, reasoning and developer messages. Common credential patterns are redacted, but review for sensitive text before sharing. Never publish the file without authorization.
