---
name: publish-drive-lakewood
description: Commit, push, and publish the latest Drive Lakewood app.
disable-model-invocation: true
---

# Publish Drive Lakewood

Run this only when the user invokes `/publish-drive-lakewood`.

1. Confirm this is a cloud agent. If it is a local agent, stop and say publishing needs a cloud agent.
2. Commit and push any uncommitted game changes. Follow `.cursor/skills/commit-and-push/SKILL.md`. Do not commit zips, caches, or secrets.
3. Serve the app locally if nothing is already serving it, for example `python3 -m http.server 8000 --bind 127.0.0.1` from the repo root.
4. Call `publish-app` with `suggested_slug` set to `drive-lakewood` and that local preview URL.
5. Report whether the publish is waiting on confirmation, whether the security review passed, and the live link if one is returned. If the review blocks the publish, report the reasons it gave.
