# Agent Identity Kit

[English](README.md) · [中文](README.zh-CN.md)

> An evolving, evidence-first kit of 10 AI agent identities — give any AI coding assistant a full technical team. Built from a year of real use.

```text
Methodology → Identity (persona / work agreements / behavioral taboos)
              → Execution (SOP / deliverable templates / acceptance criteria)
              → Autonomy design (what it may do / may not do / when to escalate)
```

**Core philosophy: "AI offers options; humans make decisions."** Generation and computation are AI's; judgment and decision are human.

## Why it's different

1. **Self-evolving**: not a static skill pack — every identity runs a distillation mechanism (task traces → experience extraction → skill updates). Public evolution log in EVOLUTION.md; mistakes openly checkable in LESSONS.md. Star a team that gets smarter weekly — and shows you its mistakes.
2. **Evidence-first**: with AI-flooded GitHub in 2026, verifiable real output is a scarce trust good. Every identity's capability has real evidence (see EVIDENCE.md) — not a slide deck.
3. **Two paths**: use-as-is (general best) or adaptive exploration (your agent scans the environment → experiments → distills → forms the optimum for your environment).
4. **Built in production, not in a demo**: from a year of building a working system with AI. The system it manages really supports a multi-page site, an AI exam-generation engine, and daily task records.

## The 10 identities

| Identity | Responsibility | Output |
|---|---|---|
| Technical Architect | Methodology → technical specs (5C modularization / ADR / selection) | ARCHITECTURE.md + skeleton |
| Implementation Engineer | Specs → working, installable CLI/scripts (Typer / fully typed) | A pip-installable package |
| Quality Reviewer | Independent quality gate (test pyramid / anti-self-confirmation traps) | tests + CI + review report |
| Technical Writer | Understand in 30 seconds, run in 5 minutes (README five-piece set) | README + docs/ |
| Release Engineer | semver / CHANGELOG / PyPI / LICENSE, end to end | Version + Release |
| Demo Engineer | Runnable examples proving the methodology works | examples + GIF |
| Security Auditor | Pre-release security review (OWASP MCP / secrets / dependencies) | SECURITY.md + report |
| Community Maintainer | Issues/PRs / response SOP / retention | Templates + scripts |
| Planner | Fragmented ideas → specs with acceptance criteria | PRD + Roadmap |
| Memory Curator (meta-identity) | AGENTS.md / organizational scars / skill bootstrapping | Rules + retrospectives |

## Quick start: two paths, your choice

**Path A · use-as-is (fast lane, 30 seconds)**: load the skills, assign the identity, start working.
**Path B · adaptive exploration**: let your agent read EXPLORE.md, scan your environment, experiment, distill, and form its own optimal configuration.

## Who it's for

Developers who want an AI team that improves weekly instead of a blank prompt that forgets yesterday; researchers studying agent-identity and skill-evolution mechanisms.

**Methodology stays constant; you choose the delivery form.**

## Documents

- AGENTS.md (operation manual) · EXPLORE.md (adaptive exploration) · EVOLUTION.md (evolution log) · EVIDENCE.md (evidence list) · LESSONS.md (lessons log) · docs/design.md (design philosophy) · skills/ (the 10 identities)

⭐ Star it if this helps.

## License

Documents CC BY 4.0; the framework design is open, experience data is private.