# Agent Identity Kit · AI 技术团队身份技能包

[![Docs Check](https://github.com/3loveljw2/agent-identity-kit/actions/workflows/docs-check.yml/badge.svg)](https://github.com/3loveljw2/agent-identity-kit/actions/workflows/docs-check.yml)

> **给任何 AI 编码助手一支"技术团队"——10 个可加载的身份技能，会进化，附公开踩坑日志。**
> 一年真实项目里磨出来的角色分工与审查协议，不是空项目里的设计。

## 这是什么

一个 **Agent 身份技能包**：10 个可加载的 AI 子代理身份（SKILL.md 格式，Claude Code / Cursor / Codex / Gemini CLI 均兼容），覆盖开源项目全链路：

| 身份 | 职责 | 产出 |
|---|---|---|
| **Technical Architect** 技术架构师 | 方法论 → 技术规格（5C 模块化 / ADR / 选型） | ARCHITECTURE.md + 骨架 |
| **Implementation Engineer** 实现工程师 | 规格 → 能跑能装的 CLI/脚本（Typer / 类型完备） | pip install 的包 |
| **Quality Reviewer** 质量审查官 | 独立质量门禁（测试金字塔 / 防自证陷阱） | tests + CI + 审查报告 |
| **Technical Writer** 文档工程师 | 30 秒看懂 / 5 分钟跑通（README 五件套，英文全包） | README + docs/ |
| **Release Engineer** 发布工程师 | semver / CHANGELOG / PyPI / LICENSE 一条龙 | 版本 + Release |
| **Demo Engineer** 演示工程师 | 能跑的例子证明方法论有效 | examples + GIF |
| **Security Auditor** 安全审计官 | 公开前安全审查（OWASP MCP / 密钥 / 依赖） | SECURITY.md + 报告 |
| **Community Maintainer** 社区维护官 | Issue/PR / 24h 响应 / 贡献者留存 | 模板 + 话术 |
| **Planner** 策划官 | 碎片想法 → 带验收标准的规格（PRD / 范围控制） | PRD + Roadmap |
| **Memory Curator** 记忆管家（元身份） | AGENTS.md / 组织伤疤 / 技能自举 | 规则 + 复盘 |

## 为什么这个技能包不一样

**① 自进化（Self-Evolving）**
这不是静态的技能文件集。每个身份按"蒸馏机制"运转：任务留痕 → 经验提炼 → 技能更新，进化记录在 [EVOLUTION.md](EVOLUTION.md) 公开可见，踩坑教训在 [LESSONS.md](LESSONS.md) 公开可查——**你 star 的是一个每周在变聪明、且把错误也摊开给你看的团队**。

**② 实证优先（Evidence-First）**
2026 年 GitHub 被 AI 生成内容淹没，能打开验证的东西不多。每个身份都对应真实用过的场景与可跑的测试（见 [EVIDENCE.md](EVIDENCE.md)）：流程能复现、测试能失败、踩过的坑写在 [LESSONS.md](LESSONS.md)——不是 PPT。

**③ 双路径（Two Paths）**
不给你唯一的死路径：**落地即用**（通用最优）或**自适应探索**（[EXPLORE.md](EXPLORE.md)，你的 Agent 扫描环境→试验→蒸馏→形成你环境的最优）。方法论不变，交付形态你选。

**④ 从真实系统里长出来的（Not a demo）**
这套东西不是在空项目里设计出来的。它来自一个每天在用的系统：出卷、资料整理、站点发布、任务留痕——每个角色都是被具体某件事逼出来的，不是先定职位再找需求。

## 快速开始：两条路，你选

**路径 A · 落地即用（快车道，30 秒）**

```bash
git clone https://github.com/3loveljw2/agent-identity-kit.git
cp -r agent-identity-kit/skills/* ~/.claude/skills/   # Claude Code
# 或 Cursor / Codex / Gemini CLI 的对应 skills 目录
```

加载后，Agent 立即拥有 10 个身份的**核心能力 + 工作流程 + 交付物模板 + 验收标准 + 自主性边界**。

**路径 B · 自适应探索（定制化，让 Agent 找到你环境的最优）**

不满足于"通用最优"？按 [EXPLORE.md](EXPLORE.md) 协议走：你的 Agent 扫描你的环境 → 评估匹配度 → 小规模试验 → 蒸馏适配 → 形成**你的个人化技能包**，并持续进化。

> 两条路共享同一套方法论（10 身份能力不变），区别只在交付后是否再适配。建议先用 A 跑通，再决定要不要走 B 深挖。

## 进化协议（如何贡献/如何让技能包成长）

见 [AGENTS.md](AGENTS.md)——六域操作手册 + 蒸馏机制说明。核心：

```
用技能包做任务 → 任务留痕（task-log）→ 满 N 条触发蒸馏 → 提炼共性
→ 更新对应 SKILL.md（版本 +1）→ 记录进 EVOLUTION.md
```

## 文档

- [AGENTS.md](AGENTS.md) — AI 操作手册（怎么用/怎么进化）
- [EXPLORE.md](EXPLORE.md) — **路径 B 自适应探索协议**（让 Agent 找到你环境的最优）
- [EVOLUTION.md](EVOLUTION.md) — 进化日志（版本历史，公开可见的成长记录）
- [EVIDENCE.md](EVIDENCE.md) — 实证清单（能力可信度证据）
- [LESSONS.md](LESSONS.md) — **踩坑日志**（真实错误与教训，组织伤疤——为什么这些技能可靠）
- [llms.txt](llms.txt) — AI 索引
- [docs/design.md](docs/design.md) — 技能包设计哲学

## 配套资产（同一作者的生态）

- [self-evolving-agent](https://github.com/3loveljw2/self-evolving-agent) — 这套技能包的"记忆系统底座"（五层架构 + 蒸馏机制）
- [trace-dig-method](https://github.com/3loveljw2/trace-dig-method) — 技能包内部的方法论引擎（溯源深挖法）
- [autonomous-proposition](https://github.com/3loveljw2/autonomous-proposition) — 技能包实战产出（AI 出卷方法论）

## License

[CC BY 4.0](LICENSE) — 署名即可自由使用、修改、分享。你的 Agent 团队，随时带走。

---

⭐ 如果这套身份技能包对你有用，点个 star——让更多 AI 拥有"越用越懂自己"的团队。

---

# Agent Identity Kit · English Version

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
