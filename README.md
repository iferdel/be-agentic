# agent-delivery-kit

A workflow for delivering software with AI agents: plan, build, test, review, and open a pull request.

**Status: early.** This is the basic structure. The `delivery` plugin has no skills yet.

## Idea

- **Agnostic core.** Skills don't assume a language, ticket tracker, git host or AI agent. Those are set in a project's config.
- **Proof before "done".** Work is reviewed by an agent that didn't write it, and "ready" means the checks passed.
- **People merge.** Agents stop at a pull request.

## Planned for v0.1

- Plan, build and verify skills, with tickets as Markdown files
- GitHub pull requests
- Independent review and a readiness check
- An agent that investigates failed CI
- A project context generator

Jira and parallel agents come later. Linux and Windows are both supported targets.

## Layout

```text
.claude-plugin/marketplace.json   lists the plugins in this repo
plugins/delivery/                 the workflow
tests/check_structure.py          checks manifests and skills
```

## Check

```bash
python3 tests/check_structure.py   # on Windows: python tests/check_structure.py
```

## Licence

[MIT](LICENSE). See [NOTICE.md](NOTICE.md) for the projects this builds on.
