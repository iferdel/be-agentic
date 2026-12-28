# Working on this repo

- Skills live in `plugins/<plugin>/skills/<name>/SKILL.md`. The folder name and the `name` field must match.
- Keep skill bodies free of specific languages, test tools, trackers, git hosts and agents. Put those in config or in a contract file.
- Never commit company names, ticket keys, internal URLs, work email addresses or secrets. This repo is public.
- Skills that use tickets end with the same `## Local tickets` section. Change it in all of them; the structure check compares them.
- When you copy or adapt a file from someone else's project, add its copyright line and licence text to `NOTICE.md` in the same commit. Create the file if it doesn't exist.
- Scripts must work on Linux and Windows.
- Run `python3 tests/check_structure.py` and `python3 -m unittest discover -s tests` before committing.
