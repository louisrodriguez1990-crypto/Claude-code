# CLAUDE.md

This file provides guidance to AI coding assistants (Claude, Copilot, etc.) when working
with this repository. Keep it up-to-date as the codebase evolves.

---

## Project Overview

**Repository:** `louisrodriguez1990-crypto/Claude-code`
**Purpose:** A Claude Code project managed via the Claude Agent SDK. This repository serves
as the canonical workspace for AI-assisted development workflows, integrations, and tooling
built on top of [Claude Code](https://github.com/anthropics/claude-code).

---

## Repository Structure

```
Claude-code/
├── CLAUDE.md          # This file — AI assistant guidance
├── requirements.txt   # Python dependencies
├── .git/              # Git metadata (never modify directly)
└── src/
    └── agent.py       # Main AI agent entry point (Claude Agent SDK)
```

> **Note for AI assistants:** As new directories and files are added, update the tree above
> to reflect the current state.

---

## Development Workflow

### Branching Strategy

- **Main branch:** `main` (protected; never push directly)
- **Feature branches:** `claude/<short-description>-<session-id>` — all AI-assisted work
  happens here
- **Human branches:** `feat/<description>`, `fix/<description>`, `chore/<description>`

Always confirm the active branch before making commits:

```bash
git branch --show-current
```

### Commit Conventions

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <short summary>

[optional body]

[optional footer]
```

| Type       | When to use                                    |
|------------|------------------------------------------------|
| `feat`     | New feature or capability                      |
| `fix`      | Bug fix                                        |
| `docs`     | Documentation only changes                    |
| `chore`    | Build, tooling, dependency updates             |
| `refactor` | Code change that neither fixes nor adds a feat |
| `test`     | Adding or updating tests                       |
| `ci`       | CI/CD pipeline changes                         |

**Example:**

```
feat(auth): add OAuth2 token refresh logic

Implements automatic token refresh 60 seconds before expiry
to prevent mid-session failures.
```

### Push Protocol

```bash
git push -u origin <branch-name>
```

- Branch names **must** start with `claude/` for AI-initiated branches.
- Only retry on network errors (up to 4 times with exponential backoff: 2s, 4s, 8s, 16s).
- Never force-push to `main` or shared branches.

---

## Key Conventions for AI Assistants

### General Principles

1. **Read before editing.** Always read a file before modifying it.
2. **Minimal changes.** Only change what is directly requested or clearly necessary.
3. **No speculative improvements.** Do not refactor, add docstrings, or improve code
   outside the scope of the task.
4. **Prefer editing over creating.** Extend existing files rather than creating new ones.
5. **No over-engineering.** Three similar lines is better than a premature abstraction.

### Security

- Never commit secrets, API keys, `.env` files, or credentials.
- Validate input at system boundaries (user input, external API responses).
- Do not introduce command injection, XSS, SQL injection, or other OWASP Top 10 issues.
- If insecure code is written by mistake, fix it immediately before proceeding.

### File Operations

| Task                  | Preferred tool        | Never use              |
|-----------------------|-----------------------|------------------------|
| Read a file           | `Read` tool           | `cat`, `head`, `tail`  |
| Edit a file           | `Edit` tool           | `sed`, `awk`           |
| Create a file         | `Write` tool          | `echo >`, `cat <<EOF`  |
| Search file names     | `Glob` tool           | `find`, `ls`           |
| Search file contents  | `Grep` tool           | `grep`, `rg`           |

### Risky Actions — Always Confirm First

The following require explicit user confirmation before proceeding:

- Deleting files, branches, or directories
- Force pushing (`git push --force`)
- Running `git reset --hard` or `git clean -f`
- Dropping database tables or modifying shared infrastructure
- Posting to external services (GitHub issues/PRs, Slack, email)
- Amending already-published commits

### Avoiding Common Mistakes

- Do NOT use `--no-verify` to bypass hooks — fix the underlying issue instead.
- Do NOT add backwards-compatibility shims for code that is simply being deleted.
- Do NOT add error handling for scenarios that cannot realistically occur.
- Do NOT use `git add -A` or `git add .` — stage specific files by name to avoid
  accidentally committing sensitive files.

---

## Testing

> Populate this section as test infrastructure is added.

- Run all tests before committing.
- Fix failing tests before marking a task complete.
- Do not skip or comment out tests to make CI pass.

```bash
# Example (update with real commands as they are established):
# npm test
# pytest
# go test ./...
```

---

## Environment & Dependencies

> Update this section as the tech stack is established.

| Concern          | Details                                      |
|------------------|----------------------------------------------|
| Language(s)      | Python 3.11+                                 |
| Package manager  | pip (`requirements.txt`)                     |
| Runtime          | `python src/agent.py "<prompt>"`             |
| CI/CD            | TBD                                          |
| Claude model IDs | Opus 4.6: `claude-opus-4-6` · Sonnet 4.6: `claude-sonnet-4-6` · Haiku 4.5: `claude-haiku-4-5-20251001` |

When building features that call the Claude API, default to the latest and most capable
model (`claude-opus-4-6` or `claude-sonnet-4-6`) unless latency or cost constraints
require otherwise.

---

## Useful References

- [Claude Code documentation](https://docs.anthropic.com/en/docs/claude-code)
- [Claude Agent SDK](https://docs.anthropic.com/en/docs/agents)
- [Anthropic API reference](https://docs.anthropic.com/en/api)
- [Conventional Commits spec](https://www.conventionalcommits.org/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)

---

*Last updated: 2026-03-14 — Update this file whenever the project structure, tooling, or
conventions change significantly.*
