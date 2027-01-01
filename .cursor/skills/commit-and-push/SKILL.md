---
name: commit-and-push
description: Stage, commit, and push Drive Lakewood git changes, and write a commit message from the diff. Use when the user asks to commit, push, ship, save to git, or put the current work on GitHub.
---

# Commit and Push

Run this only when the user explicitly asks to commit, push, or ship the current work. Draft the commit message from the actual diff. Do not invent a message before inspecting the changes.

## Safety

- Never update git config.
- Never skip hooks (`--no-verify`, `--no-gpg-sign`).
- Never force-push, especially to `main`.
- Never amend unless the user asked to amend and the last commit is yours, unpushed, and not rewritten by a hook.
- Never commit files that look like secrets (`.env`, credentials, tokens). Warn the user if they asked to include those.
- Do not push unless the user asked to push, or asked to commit and push / ship the work.
- If a hook rejects the commit, fix the issue and make a new commit. Do not amend a failed commit.

## Workflow

1. In the Drive Lakewood repo root, run these in parallel:
   - `git status`
   - `git diff`
   - `git diff --cached`
   - `git log -8 --format=%s`
   - `git branch -vv`

2. If there is nothing to commit and the branch is not ahead of the remote, stop and say there is nothing to ship.

3. Read the unstaged and staged diffs. Draft a concise 1-2 sentence commit message in this repo's style: a sentence that starts with a verb and explains why the change exists, not a file list.
   - Match recent messages such as `Add dynamic weather system with rain, snow, and blizzard conditions affecting driving physics and visuals`.
   - Use `Add` for new work, `Update` for an enhancement, `Fix` for a bug, `Restore` when putting reverted work back.

4. Stage only the relevant files. Leave out local junk, caches, zips, and secrets. On Windows PowerShell:

```powershell
git add -- "Drive Lakewood.html" "Drive Lakewood_files/main.js.download"
```

5. Commit with a here-string so the message is not mangled:

```powershell
git commit -m @"
Restore the larger phone steering wheel after the merge.

"@
```

6. If the user asked to push, and the commit succeeded:

```powershell
git push -u origin HEAD
```

   Use the current branch. If the branch already tracks a remote, `git push` is enough.

7. Run `git status` again. Report the commit message, the files included, and whether the push reached `origin`.

## If something fails

- Commit rejected by a hook: fix the problem, then create a new commit.
- Push rejected because the remote moved: pull with rebase only if the user wants that. Do not force-push.
- Auth failure: report the error. Do not change remotes or git config.
