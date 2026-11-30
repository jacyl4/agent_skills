---
name: github-workflows
description: Work with GitHub Actions CI/CD workflows - read live syntax, monitor runs, and debug failures. Use when writing, running, or debugging GitHub Actions workflows.
---

# GitHub Workflows

**Mission:** Work with GitHub Actions without using stale training data. All syntax, versions, and parameters come from live sources.

---

## Workflow Runs

Use the [GitHub CLI run commands](https://cli.github.com/manual/gh_run). Confirm the repository with `-R OWNER/REPO` when the working directory uses a proxy or has multiple remotes. Run the subcommand with `--help` to check its available arguments.

**Routing Table:**

| When You Need | Command |
|---------------|---------|
| List recent runs | `gh run list -R OWNER/REPO` with `--branch BRANCH` as needed |
| Monitor a running workflow | `gh run watch RUN_ID -R OWNER/REPO` |
| Propagate a failing run to a script | `gh run watch RUN_ID --exit-status -R OWNER/REPO` |
| See why a run failed | `gh run view RUN_ID --log-failed -R OWNER/REPO` |
| Get test pass/fail counts | Check the test reporter's summary, log, or uploaded report |
| Search logs | Read `gh run view RUN_ID --log -R OWNER/REPO` output and match the requested pattern |
| Wait for deployment evidence | Watch the run, then check the deployment job's conclusion and reported output |

---

## Documentation Routing

**Base URL:** `https://docs.github.com/en/actions/reference/workflows-and-actions/`

**Before writing any workflow syntax:**
- [ ] Fetch the relevant `.md` file from the URL above
- [ ] Read only the section you need

| Task | File | Section |
|------|------|---------|
| Create workflow | workflow-syntax.md | `name`, `on`, `jobs` |
| Set triggers | workflow-syntax.md | `on` |
| Set permissions | workflow-syntax.md | `permissions` |
| Concurrency | workflow-syntax.md | `concurrency` |
| Reusable workflow | workflow-syntax.md | `on.workflow_call` |
| Annotations | workflow-commands.md | "Setting an error/warning/notice message" |
| Output variables | workflow-commands.md | "Environment files" |
| Conditionals | expressions.md | "Operators", "Functions" |
| Contexts | contexts.md | "<context> context" |
| Events | events-that-trigger-workflows.md | Event tables |

---

## Version Verification

| What | Where |
|------|-------|
| Action versions | Read the workflow's `uses` refs and compare them against the corresponding action repository's releases or tags |
| Node.js LTS | `curl -s https://nodejs.org/dist/index.json \| jq '.[0].version'` |

---

## Validation Constraint

**"No errors" is not validation.** Prove observable change:

```
BEFORE: [specific state]
AFTER:  [different state]
EVIDENCE: [workflow run output or test report]
```

---

## References

- `references/gh/SKILL.md` — gh CLI reference
