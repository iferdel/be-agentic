# be-agentic

A workflow for delivering software with AI agents: plan, build, test, review, and open a pull request.

## The workflow

| Step | What happens | Who decides | Status |
|---|---|---|---|
| 1. Context | The agent reads your code, or interviews you, and writes `docs/context` | You correct it | **Works** |
| 2. Ticket | One change, with a clear definition of done, saved as a Markdown file | You approve it | **Works** |
| 3. Plan | The agent proposes the steps, and a proof for each "done" item | You approve it | **Works** |
| 4. Build | The agent writes the code and tests on a branch | | Planned |
| 5. Review | A second agent, which didn't write the code, checks it | | Planned |
| 6. Pull request | The agent opens it, and looks into failed CI | You merge | Planned |

Do step 1 once per project, then repeat steps 2 to 6 for each change.

## Start

Clone this repo once, anywhere outside your project:

```bash
git clone https://github.com/iferdel/be-agentic.git ~/be-agentic
```

Then open your AI agent **in your own project** and tell it:

> Run `~/be-agentic/tools/context-generator/init-context.sh` from the root of this project, then follow the prompt it prints. Ask me about anything you can't find in the repo.

On Windows, use `init-context.ps1`. To run it yourself, or to get more files for a bigger project, see the [context generator](tools/context-generator/README.md).

### Create and plan a ticket

In Claude Code, install the plugin once:

```text
/plugin install delivery --marketplace iferdel/be-agentic
```

Then say what you want, such as "create a ticket for password reset". The agent shows you a draft and saves it only after you say yes. Tickets are files in `tickets/`, meant to be committed with your code.

Next, say "plan ticket APP-1". If the ticket is too vague to plan, the agent helps you fix it first. The approved plan is saved in the ticket's notes.

## Idea

- **Agnostic core.** Skills don't assume a language, ticket tracker, git host or AI agent. Those are set in a project's config.
- **Proof before "done".** Work is reviewed by an agent that didn't write it, and "ready" means the checks passed.
- **People merge.** Agents stop at a pull request.

## Planned for v0.1

- Build and verify skills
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

[MIT](LICENSE)
