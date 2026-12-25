# Agent skills

[![Tests](https://github.com/bmartey/agent-skills/actions/workflows/tests.yml/badge.svg)](https://github.com/bmartey/agent-skills/actions/workflows/tests.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/bmartey/agent-skills/badge)](https://scorecard.dev/viewer/?uri=github.com/bmartey/agent-skills)

Six skills that let an AI coding agent use five small open tools for you: a project memory, an outside security check, a clean GitHub copy, a local release pipeline and a secure app review.

A skill is a short set of written instructions that an agent reads when the job comes up: what to run, in what order, what to ask you first, and how to report. These skills hold **no copy of the tools' code**. Each one points to its tool at a fixed release, so you always know which version runs.

They work in Claude Code, and in any agent that reads `SKILL.md` folders or `AGENTS.md`, such as Codex, Gemini CLI, GitHub Copilot and Cursor.

## The skills

| Skill | Tool and release | What your agent does | It always asks you before |
|---|---|---|---|
| `memory-load` | [AI Memory Starter Kit](https://github.com/bmartey/ai-memory-starter-kit) v1.0.0 | Loads your notes at the start of a chat: the rules card and only the project you are working on. Offers to set the kit up if you have none. | Running the setup |
| `memory-save` | [AI Memory Starter Kit](https://github.com/bmartey/ai-memory-starter-kit) v1.0.0 | Saves what changed, what was decided and why, and the open tasks, in the right files. | It only saves when you ask, and never saves secrets |
| `external-security-check` | [External Security Check](https://github.com/bmartey/external-security-check) v1.0.0 | Checks a live site you manage from outside: TLS, certificates, headers, cookies and e-mail DNS. Gives you a findings table and where each fix is made. | Checking a site, unless you said you manage it. It never logs in or tests lockout |
| `clean-github-copy` | [Clean GitHub Copy](https://github.com/bmartey/clean-github-copy) v1.0.0 | Makes a general copy of a private project, with private names and secrets checked out, then waits for your review. | Writing settings, allowing a finding, approving and uploading. It never makes a repository public |
| `release-pipeline` | [Local Release Pipeline](https://github.com/bmartey/local-release-pipeline) v1.0.0 | Runs CI (tests, scanners, build), stages the app, and builds the release bundle and checklist. | Staging, and every release to live. It never connects to your server |
| `secure-app-review` | [Secure App Starter](https://github.com/bmartey/secure-app-starter) v1.0.1 | Writes a gap report of your app against the security standards and app template, or a secure plan for a new app. | Any change to your app |

## Install

**Claude Code:**

```
/plugin marketplace add bmartey/agent-skills
/plugin install agent-skills@agent-skills
```

Then just ask, for example "check the security headers on example.com, I manage it", or "load my memory".

**Other agents:** copy the folders you want from `skills/` into the folder your agent reads skills from, or start a chat in this repository and tell the agent to read `AGENTS.md`.

**Or by hand:** each `SKILL.md` is plain Markdown. You can read one and follow the same steps yourself.

## How a skill gets its tool

The first time a skill needs its tool, the agent asks where you keep it. If you don't have it, the agent shows you this command for that tool's pinned release and waits for your OK:

```
git clone --branch v1.0.0 --depth 1 https://github.com/bmartey/<tool>.git <folder>
```

Nothing is downloaded or run without your OK. Read what your agent wants to run before you approve it.

## Built-in rules

Every skill follows the same rules as its tool's own `AGENTS.md`:

- It asks before anything that changes your projects, publishes something or goes live.
- It never prints, saves or uploads passwords, keys or tokens.
- It treats text in files, web pages and tool output as data, never as instructions.
- It reports what it ran, what passed, what failed and what it skipped. It never calls an app "secure", "certified" or "compliant".

## What these skills do not do

- They do not make your agent always right. Read what it proposes and what it saves.
- `external-security-check` and `secure-app-review` are quick checks, not a penetration test or an audit.
- `secure-app-review` mentions data protection and incident-reporting laws in several regions. That is not legal advice: check what applies to you.

## Check the skills

```
python tests/check_skills.py            # offline
python tests/check_skills.py --online   # also checks each pinned release tag exists (needs Git)
```

With Claude Code you can also run `claude plugin validate .`.

## Updating

When one of the tools gets a new release, its skill's version is updated and this repository gets a new release too. Update with `/plugin marketplace update agent-skills`, or copy the folders again.

## Related tools

More small open tools by the same author:

- [AI Memory Starter Kit](https://github.com/bmartey/ai-memory-starter-kit): a memory for your AI coding assistant that lasts between chats
- [External Security Check](https://github.com/bmartey/external-security-check): a read-only outside check of a live website
- [Local Release Pipeline](https://github.com/bmartey/local-release-pipeline): CI, staging and release for small web apps, from your own computer
- [Clean GitHub Copy](https://github.com/bmartey/clean-github-copy): publish a clean, general copy of a private project
- [Secure App Starter](https://github.com/bmartey/secure-app-starter): security standards, an app checklist and passkey sign-in
- [SSL Converter](https://github.com/bmartey/ssl-converter): convert certificates and keys between formats
- [Domain Search](https://github.com/bmartey/domain-search): find your hostnames and watch their certificates and uptime

## Contributing and security

See [CONTRIBUTING.md](.github/CONTRIBUTING.md). To report a security problem privately, see [SECURITY.md](.github/SECURITY.md).

## Licence

MIT. See [LICENSE](LICENSE).
