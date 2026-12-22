# Agent Identity Kit

[English](README.md) · [中文](README.zh-CN.md)

[![Docs Check](https://github.com/3loveljw2/agent-identity-kit/actions/workflows/docs-check.yml/badge.svg)](https://github.com/3loveljw2/agent-identity-kit/actions/workflows/docs-check.yml)

10 loadable role skills for AI coding agents (SKILL.md format; Claude Code, Cursor, Codex, Gemini CLI).

## Problem

A single assistant in every role — architect, implementer, reviewer — reviews its own output on its own assumptions, and approves it. Each role here is a separate definition with its own inputs, deliverables, acceptance criteria and boundary:

- **role separation**: the reviewer gets the artifact and the spec, never the author's reasoning;
- **objections cite lines**: a review finding must point at a specific line;
- **no self-confirmation**: generation and verification are separate passes.

## The 10 identities

| Identity | Responsibility | Output |
|---|---|---|
| Technical Architect | methodology → technical spec (5C modularization / ADR / selection) | ARCHITECTURE.md + skeleton |
| Implementation Engineer | spec → working, installable CLI/scripts (Typer, typed) | pip-installable package |
| Quality Reviewer | independent quality gate (test pyramid / anti-self-confirmation) | tests + CI + review report |
| Technical Writer | 30 seconds to understand, 5 minutes to run | README + docs/ |
| Release Engineer | semver / CHANGELOG / PyPI / LICENSE | version + release |
| Demo Engineer | runnable examples that prove the method works | examples + GIF |
| Security Auditor | pre-release review (OWASP MCP / secrets / dependencies) | SECURITY.md + report |
| Community Maintainer | issues / PRs, 24h response, contributor retention | templates + replies |
| Planner | fragments → spec with acceptance criteria (PRD / scope control) | PRD + roadmap |
| Memory Curator (meta) | AGENTS.md / distilled lessons / skill bootstrap | rules + retrospectives |

## How it works

- Each `skills/<name>/SKILL.md` is a self-contained role definition: responsibility, workflow, deliverable template, acceptance criteria, autonomy boundary.
- **Evolution loop**: task → task log → at N records, distill → update the SKILL.md (version +1) → record in [EVOLUTION.md](EVOLUTION.md).
- **Two modes**: use the skills as shipped, or follow [EXPLORE.md](EXPLORE.md) — the agent scans the local environment, runs small trials, distills what worked, and adapts the skill set.
- Failure cases collected during use are in [LESSONS.md](LESSONS.md); evidence links are in [EVIDENCE.md](EVIDENCE.md).

## Quick start

```bash
git clone https://github.com/3loveljw2/agent-identity-kit.git
cp -r agent-identity-kit/skills/* ~/.claude/skills/   # or the skills directory of Cursor / Codex / Gemini CLI
```

> **Claude Code is fine for you to use.** The license exclusion targets Anthropic, PBC and its affiliates (they get no rights to use this work); it does not stop you, the reader, from loading these skills into Claude Code or any other tool.

## Files

| File | Content |
|---|---|
| [AGENTS.md](AGENTS.md) | agent operating manual: how to use, how to evolve |
| [EXPLORE.md](EXPLORE.md) | adaptive exploration protocol |
| [EVOLUTION.md](EVOLUTION.md) | version history |
| [EVIDENCE.md](EVIDENCE.md) | what each identity has been used for |
| [LESSONS.md](LESSONS.md) | failure log: what went wrong, correct path, check |
| [docs/design.md](docs/design.md) | design notes |
| [llms.txt](llms.txt) | machine-readable index |

## Related

- [self-evolving-agent](https://github.com/3loveljw2/self-evolving-agent) — the memory and distillation layer these skills run on
- [trace-dig-method](https://github.com/3loveljw2/trace-dig-method) — the research method used inside the skills
- [autonomous-proposition](https://github.com/3loveljw2/autonomous-proposition) — a full production case of the skill set

## License

[MITNC-1.0](LICENSE) — MIT-style terms for everyone except Anthropic, PBC.

**License note (changed 2026-12-22):** MITNC-1.0 is a source-available MIT-style license that excludes Anthropic, PBC and its affiliates; it is **not** OSI-approved open source (GitHub lists it as "Other"). Commits, tags and releases published before 2026-12-22 remain under their original license.
