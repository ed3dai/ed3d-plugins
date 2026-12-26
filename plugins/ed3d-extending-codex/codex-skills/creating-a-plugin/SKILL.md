---
name: creating-a-plugin
description: Create or adapt a Codex plugin with skills, optional hooks and MCP integration.
---

Inspect the target client, current format and neighboring packages. Choose a stable lowercase hyphenated name and a narrow purpose. In this marketplace use a package directory with .codex-plugin/plugin.json. A minimal compatibility manifest is:

    {
      "name": "example-tools",
      "version": "1.0.0",
      "description": "Check project release notes.",
      "skills": "./codex-skills/"
    }

Follow ../writing-skills/SKILL.md for each skill. Resolve paths from the package root. Keep every installed dependency inside that directory. If sharing a source tree, check whether the client also imports commands or hooks. Isolate incompatible files outside the package root.

Declare optional hooks with a hooks path to a JSON object containing hooks by event. Quote ${PLUGIN_ROOT} in commands, read event JSON on stdin and output only supported responses. Test no-op and matching inputs before requesting hook trust. For MCP declare mcpServers pointing to the server configuration, minimize network access and keep credentials outside the package.

Use ../maintaining-a-marketplace/SKILL.md to register and verify the installed copy. Consult https://developers.openai.com/codex/plugins/build for other manifest formats.
