# be-agentic

A workflow for delivering software with AI agents: plan, build, test, review, and open a pull request.

**Status: early.** The [context generator](tools/context-generator/README.md) works. The `delivery` plugin has no skills yet.

## Idea

- **Agnostic core.** Skills don't assume a language, ticket tracker, git host or AI agent. Those are set in a project's config.
- **Proof before "done".** Work is reviewed by an agent that didn't write it, and "ready" means the checks passed.
- **People merge.** Agents stop at a pull request.

## Planned for v0.1

- Plan, build and verify skills, with tickets as Markdown files
- GitHub pull requests
- Independent review and a readiness check
- An agent that investigates failed CI

Jira and parallel agents come later. Linux and Windows are both supported targets.

## Layout

```text
.claude-plugin/marketplace.json   lists the plugins in this repo
plugins/delivery/                 the workflow
tools/context-generator/          explains a project to people and agents
tests/                            structure check and script tests
```

## Check

```bash
python3 tests/check_structure.py          # on Windows, use python
python3 -m unittest discover -s tests
```

## Licence

[MIT](LICENSE). See [NOTICE.md](NOTICE.md) for the projects this builds on.
