---
name: maintaining-a-marketplace
description: Register, update or validate Codex marketplace entries and local installations.
---

Inspect .agents/plugins/marketplace.json, package manifests and existing installation instructions. Preserve the marketplace name and unrelated entries. Each local entry must have a unique name matching the manifest and a source path relative to the marketplace root. For example:

    {"name":"example-tools","source":{"source":"local","path":"./plugins/example-tools"},
     "policy":{"installation":"AVAILABLE","authentication":"ON_INSTALL"},"category":"Developer Tools"}

Check paths stay inside the checkout, manifest versions match the release, and tracked files include every dependency. Review hooks and server commands before enabling them. Avoid replacing an existing user's marketplace during testing.

In a disposable home register the checkout with codex plugin marketplace add followed by its absolute path. Install each package with codex plugin add NAME@MARKETPLACE. Confirm skill paths, hook sources and enabled status using the client. Run python3 tests/codex_install.py when present. Verify behavior separately from discovery. Document installation, dependencies, trust requirements and migration steps.
