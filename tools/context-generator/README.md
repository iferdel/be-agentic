# Context generator

Gives a project a `docs/context` folder that explains it to people and agents. It copies templates, and your agent fills them in. It works with any agent, and starts one only if you use `--run`.

## Use

From the root of your project, on Linux or macOS:

```bash
path/to/init-context.sh                    # copy the core templates and print the prompt
path/to/init-context.sh --run "claude"     # copy, then start an agent with the prompt
path/to/init-context.sh --full docs/about  # all templates, in another folder
```

On Windows:

```powershell
path\to\init-context.ps1
path\to\init-context.ps1 -Run "claude"
path\to\init-context.ps1 -Full docs\about
```

The prompt is the command's last argument. The command is split on spaces, so quotes inside it don't work. Use an interactive session, so the agent can ask you questions. The target folder must not exist yet; nothing is ever overwritten.

## New project or existing one

- **No code yet:** the agent interviews you, offers options for the big choices, and marks everything as planned or proposed.
- **Existing code:** the agent reads the repo first, then asks only what the code can't tell it, such as why something was chosen.

In both cases, read the result and correct it. Then update a file in the same change that makes it untrue.

## Files

**Core, copied by default:** a README, plus

| File | Question it answers |
|---|---|
| `00_project_summary.md` | What is this, and for whom? |
| `03_system_architecture.md` | How is it built, and which qualities matter? |
| `06_risk_model.md` | What can go wrong? |
| `09_scope.md` | What is in this version, and what isn't? |
| `12_glossary.md` | What do our words mean? |
| `17_decisions.md` | What did we choose, and why? |

**With `--full`:** 12 more, for larger projects: problem statement, principles, core flow, data model, data handling, assumptions, roadmap, scenarios, publication checklist, issue reporting, implementation notes and canonical outputs.

To grow later, copy single files from `template/extra/`. The numbers never change, so a file means the same in every project.
