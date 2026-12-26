"""Smoke-test the local marketplace with Codex CLI and Python 3.9+."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def list_skills(home, env):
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
            return request("skills/list", {"cwds": [home]})["data"][0]
        finally:
            server.terminate()


class MarketplaceTest(unittest.TestCase):
    def test_install(self):
        market = read_json(ROOT / ".agents/plugins/marketplace.json")
        claude = read_json(ROOT / ".claude-plugin/marketplace.json")
        versions = {item["name"]: item["version"] for item in claude["plugins"]}
        entries = market["plugins"]
        self.assertEqual(market["name"], "ed3d-plugins")
        self.assertEqual(len(entries), len({item["name"] for item in entries}))
        self.assertEqual(
            {item["name"] for item in entries},
            {p.parent.parent.name for p in ROOT.glob("plugins/*/.codex-plugin/plugin.json")},
        )
        with tempfile.TemporaryDirectory() as home:
            env = dict(os.environ, HOME=home, CODEX_HOME=home)

            def plugin(*args):
                subprocess.run(["codex", "plugin", *args], cwd=home, env=env,
                               check=True, timeout=30)

            plugin("marketplace", "add", ROOT)
            expected = set()
            for item in entries:
                name = item["name"]
                self.assertEqual(item["source"], {"source": "local", "path": f"./plugins/{name}"})
                folder = ROOT / item["source"]["path"]
                manifest = read_json(folder / ".codex-plugin/plugin.json")
                self.assertEqual(manifest["name"], name)
                self.assertEqual(manifest["version"], versions[name])
                if "mcpServers" in manifest:
                    self.assertTrue(read_json(folder / manifest["mcpServers"])["mcpServers"])
                files = list((folder / manifest["skills"]).glob("*/SKILL.md"))
                self.assertTrue(files, name)
                for path in files:
                    header = path.read_text(encoding="utf-8").split("---", 2)[1]
                    skill = next(s[5:].strip() for s in header.splitlines() if s.startswith("name:"))
                    expected.add(f"{name}:{skill}")
                plugin("add", f"{name}@{market['name']}")

            result = list_skills(home, env)
            self.assertFalse(result["errors"])
            loaded = {s["name"] for s in result["skills"] if s.get("pluginId") and s["enabled"]}
            # Some clients additionally convert Claude commands into skills.
            self.assertIn("ed3d-plan-and-execute:starting-a-design-plan", expected)
            self.assertFalse(expected - loaded, expected - loaded)
            print(f"Verified {len(expected)} declared skills across {len(entries)} plugins.")


if __name__ == "__main__":
    unittest.main()
