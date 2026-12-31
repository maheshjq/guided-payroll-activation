# PM-002: The reviewer's Playwright MCP browser would not start

- Date: 2026-12-31
- Severity: medium (the evaluator could not validate the UI)
- Approach: environment first

## What happened

The supervising session ran the reviewer agent headless (`claude -p` with the project's `.mcp.json`) to walk the acceptance criteria in a real browser. The run ended with CHANGES REQUESTED because the live walk "could not run": the first `browser_navigate` failed with "Running as root without --no-sandbox is not supported". The same run also could not save its review file.

## Diagnosis (environment first)

1. The error came from Chromium, not from OnboardX: the UI answered `curl localhost:8000/` with 200.
2. The cloud container runs everything as root, and Chromium refuses to sandbox as root. The Playwright test suite was unaffected because Playwright's own launcher adds the flag itself; the MCP server does not.
3. `npx @playwright/mcp@0.0.88 --help` lists a `--no-sandbox` option.
4. The write failure was a second, separate environment cause: the permission rule `Write(specs/reviews/**)` passed on the command line in `dontAsk` mode did not match the path the agent used. A second attempt with `./specs/reviews/**` was also refused.

## Resolution

- `.mcp.json` now passes `--no-sandbox`, which is appropriate for containers and CI images that run as root. With it, the reviewer walked AC-01.1, AC-02.1, AC-03.2, AC-05.1, AC-07.1, AC-08.1 and AC-10.3 and saved four screenshots through the MCP server.
- For the review text, the supervising session saved the reviewer's returned output verbatim and said so in the file header. The design-critic run then used `acceptEdits` mode with Bash disallowed, and wrote its own report.

## Lessons

- KD-004: browsers driven by MCP in containers need `--no-sandbox`. A passing Playwright suite does not prove the MCP browser can start.
- KD-005: for headless agents that must write one report, use `acceptEdits` with Bash disallowed rather than path-pattern write rules in `dontAsk` mode.
