"""Smoke-test the local marketplace with Codex CLI and Python 3.10+."""

import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def list_skills(home, env):
    return inspect_client(home, env, "skills/list")


def inspect_client(home, env, method):
    # Ask the same loader used by Codex clients. No model turn is needed.
    with subprocess.Popen(
        ["codex", "app-server"], cwd=home, env=env, text=True,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    ) as server:
        def send(message):
            print(json.dumps(message), file=server.stdin, flush=True)

        def request(method, params):
            send({"id": method, "method": method, "params": params})
            for line in server.stdout:
                response = json.loads(line)
                if response.get("id") == method:
                    if "error" in response:
                        raise RuntimeError(response["error"])
                    return response["result"]
            raise RuntimeError(f"Codex closed before answering {method}")

        try:
            request("initialize", {"clientInfo": {"name": "ed3d-test", "version": "1"}})
            send({"method": "initialized"})
            return request(method, {"cwds": [home]})["data"][0]
        finally:
            server.terminate()


ISOLATED = {"ed3d-00-getting-started", "ed3d-plan-and-execute"}
HOOKS = {
    "ed3d-basic-agents": {"sessionStart"},
    "ed3d-hook-agentsmd-reminder": {"postToolUse"},
    "ed3d-hook-skill-reinforcement": {"userPromptSubmit"},
    "ed3d-hook-security-hardening": {"preToolUse", "postToolUse"},
    "ed3d-session-reflection": {"sessionStart"},
}


def package(name):
    folder = ROOT / "plugins" / name
    return folder / "codex" if name in ISOLATED else folder


NATIVE_SKILLS = {
    "ed3d-extending-codex": {
        "creating-a-plugin", "creating-an-agent", "maintaining-a-marketplace",
        "maintaining-project-context", "prompt-security-hardening", "testing-skills-with-subagents",
        "writing-codex-directives", "writing-agents-md-files", "writing-skills",
    },
    "ed3d-session-reflection": {
        "export-session-as-markdown", "review-session", "review-recent-sessions",
    },
    "ed3d-00-getting-started": {"getting-started"},
    "ed3d-basic-agents": {"using-generic-agents", "doing-a-simple-two-stage-fanout"},
    "ed3d-research-agents": {"investigating-a-codebase", "researching-on-the-internet"},
    "ed3d-plan-and-execute": {
        "asking-clarifying-questions", "brainstorming", "executing-an-implementation-plan",
        "finishing-a-development-branch", "requesting-code-review", "starting-a-design-plan",
        "starting-an-implementation-plan", "systematic-debugging", "test-driven-development",
        "using-git-worktrees", "using-plan-and-execute", "verification-before-completion",
        "writing-design-plans", "writing-implementation-plans",
    },
}


class MarketplaceTest(unittest.TestCase):
    def test_native_workflows(self):
        available = set.union(*NATIVE_SKILLS.values())
        for plugin, names in NATIVE_SKILLS.items():
            folder = package(plugin)
            manifest = read_json(folder / ".codex-plugin/plugin.json")
            self.assertEqual(manifest["skills"], "./codex-skills/")
            base = folder / manifest["skills"]
            self.assertEqual({p.parent.name for p in base.glob("*/SKILL.md")}, names)
            for name in names:
                with self.subTest(plugin=plugin, skill=name):
                    path = base / name / "SKILL.md"
                    body = path.read_text(encoding="utf-8")
                    self.assertTrue(body.startswith(f"---\nname: {name}\ndescription: "))
                    self.assertNotRegex(body, r"AskUserQuestion|TodoWrite|Task(Create|Update|List)|"
                                              r"subagent_type|<invoke|(?i:claude)|/ed3d-")
                    for link in re.findall(r"\.\./[\w-]+/SKILL\.md", body):
                        self.assertTrue((path.parent / link).is_file(), link)
                    for ref in re.findall(r"\$([a-z][a-z-]+)", body):
                        self.assertIn(ref, available)

    def test_install(self):
        market = read_json(ROOT / ".agents/plugins/marketplace.json")
        claude = read_json(ROOT / ".claude-plugin/marketplace.json")
        versions = {item["name"]: item["version"] for item in claude["plugins"]}
        entries = market["plugins"]
        self.assertEqual(market["name"], "ed3d-plugins")
        catalog_names = {item["name"] for item in entries}
        self.assertEqual(len(entries), len(catalog_names))
        self.assertEqual(catalog_names, set(NATIVE_SKILLS) | set(HOOKS) | {
            "ed3d-house-style", "ed3d-playwright",
        })
        self.assertEqual(
            catalog_names,
            {read_json(p)["name"] for p in ROOT.glob("plugins/**/.codex-plugin/plugin.json")},
        )
        with tempfile.TemporaryDirectory() as home:
            env = dict(os.environ, HOME=home, CODEX_HOME=home)

            def plugin(*args):
                subprocess.run(["codex", "plugin", *args], cwd=home, env=env,
                               check=True, timeout=30)

            plugin("marketplace", "add", ROOT)
            expected = {}
            for item in entries:
                name = item["name"]
                source = "./" + package(name).relative_to(ROOT).as_posix()
                self.assertEqual(item["source"], {"source": "local", "path": source})
                folder = ROOT / item["source"]["path"]
                manifest = read_json(folder / ".codex-plugin/plugin.json")
                self.assertEqual(manifest["name"], name)
                self.assertEqual(manifest["version"], versions.get(name, "1.0.0"))
                self.assertNotIn("claude", json.dumps(manifest).lower())
                self.assertEqual("hooks" in manifest, name in HOOKS)
                plugin("add", f"{name}@{market['name']}")
                if "skills" not in manifest:
                    self.assertIn(name, HOOKS)
                    continue
                if "mcpServers" in manifest:
                    self.assertTrue(read_json(folder / manifest["mcpServers"])["mcpServers"])
                files = list((folder / manifest["skills"]).glob("*/SKILL.md"))
                self.assertTrue(files, name)
                for path in files:
                    header = path.read_text(encoding="utf-8").split("---", 2)[1]
                    skill = next(s[5:].strip() for s in header.splitlines() if s.startswith("name:"))
                    self.assertNotIn(f"{name}:{skill}", expected)
                    expected[f"{name}:{skill}"] = path

            hooks = inspect_client(home, env, "hooks/list")
            self.assertFalse(hooks["errors"])
            actual = []
            for hook in hooks["hooks"]:
                if not hook.get("pluginId"):
                    continue
                name = hook["pluginId"].split("@")[0]
                actual.append((name, hook["eventName"]))
                self.assertTrue(hook["enabled"])
                command, script = shlex.split(hook["command"])
                self.assertEqual(command, "python3")
                installed_root = Path(script).parents[1]
                if name == "ed3d-hook-security-hardening":
                    self.assertTrue((installed_root / "hooks/check-bash-secrets.py").is_file())
                if name == "ed3d-session-reflection":
                    self.assertTrue((installed_root / "scripts/codex_session.py").is_file())
                self.assertEqual(Path(script).read_bytes(),
                                 (package(name) / "codex-hooks/handle.py").read_bytes())
            self.assertCountEqual(actual, [(p, event) for p in HOOKS for event in HOOKS[p]])

            result = list_skills(home, env)
            self.assertFalse(result["errors"])
            loaded = {s["name"]: Path(s["path"]) for s in result["skills"]
                      if s.get("pluginId") and s["enabled"]}
            self.assertIn("ed3d-plan-and-execute:starting-a-design-plan", expected)
            self.assertEqual(expected.keys(), loaded.keys())
            for name, source in expected.items():
                with self.subTest(skill=name):
                    installed = loaded[name]
                    self.assertEqual(installed.parts[-3:], source.parts[-3:])
                    self.assertEqual(installed.read_bytes(), source.read_bytes())
                    self.assertNotIn("claude", installed.read_text(encoding="utf-8").lower())
            print(f"Verified {len(expected)} declared skills across {len(entries)} plugins.")


if __name__ == "__main__":
    unittest.main()
