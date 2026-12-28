---
name: create-ticket
description: Turn a request, idea or bug report into one ticket with a checkable definition of done, saved after the user approves it. Use when the user asks to create, write or open a ticket, issue or task, or wants to define a change before building it.
---

# Create a ticket

Write down one change clearly enough that someone who missed this conversation could build it and tell when it is finished. Do not write code or plan the implementation here.

The `ticket.*` operations are defined by the project's ticket backend. Read `.be-agentic.json` in the project root. If it is missing, or `tickets.backend` is `local`, use the rules under "Local tickets" at the end of this file. For any other backend, say it isn't supported yet and stop.

## 1. Understand

- Read the project's agent instructions, and `docs/context` if it exists, mainly scope, glossary and decisions.
- Look at the code the request touches, enough to describe today's behaviour correctly.
- Run `ticket.search`. If a ticket already covers the request, show it and ask whether to continue.
- Ask only what you cannot find out and what would change the ticket, at most three questions at a time. If the request is already clear, ask nothing.

If the request goes against the project's scope or a recorded decision, say so before drafting.

## 2. Draft

- **Title:** the result, in a few words, not the technique.
- **Why:** who has the problem and what happens today. For a bug: steps to reproduce, what you expected, what happened instead.
- **Done when:** a short checklist. Each item can be answered yes or no by a test, a command or by looking at a screen. Include the failure cases that matter. For a bug, one item is a test that fails before the fix and passes after it.
- **Not included:** what a reader might wrongly assume is part of this.
- **Open questions:** only what is still unknown. Never fill a gap with a guess. Write "None" if there are none.

Avoid words nobody can check, such as "fast", "easy" or "properly"; use a number or an example, and ask if you don't have one.

If parts could be shipped separately, or the checklist grows past about seven items, suggest splitting it into several tickets and let the user choose.

Never put secrets or personal data in a ticket. It stays in the project's history.

## 3. Approve

Show the full draft and ask whether to save it. **Do not create or change any file before the user says yes.** An instruction to create a ticket is not approval of a draft they haven't seen. If they ask for changes, show the new version and ask again. If this is the first ticket, also show the prefix and folder you will use.

If nobody can answer in this session, stop after showing the draft.

## 4. Save

Run `ticket.create`, then read the ticket back to check it. Report its key and where it is. Do not commit unless the user asks.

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
