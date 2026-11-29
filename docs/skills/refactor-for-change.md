# Refactor for the next change

[한국어](refactor-for-change.ko.md) · [Download the skill](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/refactor-for-change.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)

You changed how the search endpoint writes JSON. Then you found the same policy in the status endpoint. Give your coding agent the next change you expect to make. This skill has it rehearse that change on two copies of the code and show you which files it touched and what callers received.

## Try this prompt

> Use refactor-for-change on our search and status endpoints. Capture their current responses first. The next request is to append one newline to every JSON response. Rehearse that request before and after the refactor. Show me the files and the response bytes that changed.

## What the example measures

| Check | Original structure | After the refactor |
|---|---|---|
| Files edited for the next request | `status_api.py` and `search_api.py` | `response_policy.py` |
| Responses immediately after refactoring | Record four routes | All four match in status, media type, content length and body |
| Responses after the next request | Append one LF to the two JSON responses | The same two responses gain the same byte. HTML and 404 bodies also match |

These results come from the included HTTP service. In your own project, start by checking whether both callers should follow the same policy.

## Install and run

Select this skill from the Ravifold collection in your project. For a manual install and a runnable example, follow the steps below.

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill refactor-for-change
```

1. Extract the release ZIP. The `refactor-for-change` directory contains `SKILL.md`, `scripts` and `references`.
2. Copy that directory into your project's skill directory, such as `.agents/skills/refactor-for-change/` for Codex or `.claude/skills/refactor-for-change/` for Claude Code.
3. From the extracted skill directory, run the example. It uses the Python standard library, temporary files and a loopback HTTP server.

```sh
python -B scripts/rehearsal.py
```

Check `before_files` and `after_files` for the next request's edit locations. `behavior_preserved: 4` counts matching route responses across the refactor. `rehearsal_agreement: 4` counts matching responses across the two implementations of the next request.

[Skill instructions (Korean)](../../skills/refactor-for-change/SKILL.md) · [Runnable example](../../skills/refactor-for-change/scripts/rehearsal.py) · [Methods and sources](../../skills/refactor-for-change/references/methods.md)
