---
name: plan-ticket
description: Turn an existing ticket into a short build plan with a proof for each "done when" item, saved on the ticket after the user approves it. Use when the user asks to plan a ticket, asks how a ticket should be built, or wants to start a ticket that has no plan yet.
---

# Plan a ticket

Decide how one ticket will be built and how each part of it will be proven. The plan must be enough for someone who missed this conversation. Do not change the project's code here.

The `ticket.*` operations are defined by the project's ticket backend. Read `.be-agentic.json` in the project root. If it is missing, or `tickets.backend` is `local`, use the rules under "Local tickets" at the end of this file. For any other backend, say it isn't supported yet and stop.

## 1. Read

- Run `ticket.get`. If the user gave no key, use `ticket.search` and ask which one. If the ticket doesn't exist, say so and stop; don't create one here.
- If the ticket is `done`, or already has a plan, say so and ask whether to plan it again.
- Read the project's agent instructions, and `docs/context` if it exists, mainly architecture, risks and decisions.
- Read the code the change touches, what calls it, and its tests. Find the commands the project uses to run its tests and checks. Don't assume them.

## 2. Check the ticket

The ticket is ready to plan when every "Done when" item can be answered yes or no, and no open question would change what gets built.

If it isn't ready, **do not plan yet**. Say what is unclear, suggest wording for it, and ask, at most three questions at a time. Once the user has answered, show the changed sections, and save them with `ticket.update` only after they say yes.

If the code shows that the ticket is wrong, such as a bug that can't happen that way, say so instead of planning around it.

## 3. Draft

- **Approach:** two or three sentences. If there is a real choice that is costly to undo, give the options and a recommendation, and let the user decide.
- **Steps:** in order, each small enough to review alone and leaving the project working. Name the files to change or add. For a bug, the first step is a test that fails because of the bug.
- **Proof:** a table with one row for every "Done when" item: the item, and the test, command or manual check that proves it. Prefer automated tests. If the project has none, suggest the smallest setup that fits it, using what the project already has.
- **Risks:** what could break, and how you would notice. Include anything that needs care when undoing it, such as a data change. Write "None found" if there are none.

Stay inside the ticket. If you notice other problems, list them after the draft as possible new tickets; don't add them to the plan. Don't write the code in the plan, and mark anything you couldn't check as an assumption.

If the plan grows past about seven steps, suggest splitting the ticket.

## 4. Approve

Show the full plan and ask whether to save it. **Do not create or change any file before the user says yes.** A request to plan is not approval of a plan they haven't seen. If they ask for changes, show the new version and ask again.

If nobody can answer in this session, stop after showing the plan.

## 5. Save

Run `ticket.add-note` with the subject `Plan`. Inside the note, use bold labels instead of headings, so the ticket's own sections stay clear. Keep earlier plans; the newest one counts. Don't change the status, because work hasn't started.

Read the ticket back to check it, then report where the plan is. Do not commit unless the user asks.

## Local tickets

Tickets are Markdown files committed with the code. The steps above use only the operations below, so another tracker can replace this section.

### Config

`.be-agentic.json` in the project root:

```json
{
  "tickets": { "backend": "local", "dir": "tickets", "prefix": "APP" }
}
```

`prefix` is 2 to 10 capital letters or digits, starting with a letter. If the file is missing, suggest a prefix from the project's name and create the file together with the first ticket. If it exists, keep its other settings.

### Format

One file per ticket, at `<dir>/<key>.md`:

```markdown
---
key: APP-12
title: "Let people reset a forgotten password"
type: feature
status: todo
created: 2026-01-31
updated: 2026-01-31
---

## Why

## Done when

- [ ] 

## Not included

## Open questions

## Notes
```

- **type:** `feature`, `bug` or `chore`
- **status:** `todo`, `in-progress`, `in-review`, `blocked` or `done`
- **title:** always in double quotes, with any double quote inside written as `\"`
- **Notes:** a log. Add to the end, never edit or delete earlier entries.

### Operations

- **ticket.search(words):** look through the titles and text of the files in `<dir>`. Return key, title and status.
- **ticket.get(key):** read `<dir>/<key>.md`.
- **ticket.create(title, type, body):** the number is the highest existing one plus 1, or 1 for the first; gaps are never reused. If the file already exists when you write it, take the next number. Never overwrite a ticket. Status starts as `todo`.
- **ticket.update(key, section, text):** replace the text of one section other than Notes, and change `updated`.
- **ticket.set-status(key, status):** change `status` and `updated`.
- **ticket.add-note(key, text):** append `### <date>: <subject>` and the text under `## Notes`, and change `updated`.

Dates are the current date from the system, not a guess.

### Known limit

Two branches can each create the same number. Git reports a conflict when they merge; give the newer ticket the next free number.
