# Agent Identity Kit · AI 技术团队身份技能包

[English](README.md) · [中文](README.zh-CN.md)

[![Docs Check](https://github.com/3loveljw2/agent-identity-kit/actions/workflows/docs-check.yml/badge.svg)](https://github.com/3loveljw2/agent-identity-kit/actions/workflows/docs-check.yml)

10 个可加载的 AI 编码助手角色技能（SKILL.md 格式；Claude Code、Cursor、Codex、Gemini CLI 均可加载）。

## 解决什么问题

一个助手同时担任架构、实现、审查时，会用同一套假设审查自己刚写的东西并放行。这里每个角色是一份独立定义，有自己的输入、交付物、验收标准与自主性边界：

- **角色分离**：审查者拿到的是产物与规格，不是作者的推理过程；
- **异议必须指行**：审查结论必须指向具体某一行；
- **禁止自证**：生成与验证分属不同环节。

## 10 个身份

| 身份 | 职责 | 产出 |
|---|---|---|
| Technical Architect 技术架构师 | 方法论 → 技术规格（5C 模块化 / ADR / 选型） | ARCHITECTURE.md + 骨架 |
| Implementation Engineer 实现工程师 | 规格 → 能跑能装的 CLI/脚本（Typer，类型完备） | 可 pip install 的包 |
| Quality Reviewer 质量审查官 | 独立质量门禁（测试金字塔 / 防自证） | tests + CI + 审查报告 |
| Technical Writer 文档工程师 | 30 秒看懂、5 分钟跑通 | README + docs/ |
| Release Engineer 发布工程师 | semver / CHANGELOG / PyPI / LICENSE | 版本 + Release |
| Demo Engineer 演示工程师 | 能跑的例子证明方法有效 | examples + GIF |
| Security Auditor 安全审计官 | 公开前审查（OWASP MCP / 密钥 / 依赖） | SECURITY.md + 报告 |
| Community Maintainer 社区维护官 | Issue / PR、24h 响应、贡献者留存 | 模板 + 回复 |
| Planner 策划官 | 碎片想法 → 带验收标准的规格（PRD / 范围控制） | PRD + Roadmap |
| Memory Curator 记忆管家（元身份） | AGENTS.md / 经验蒸馏 / 技能自举 | 规则 + 复盘 |

## 原理

- 每个 `skills/<名称>/SKILL.md` 是一份自包含的角色定义：职责、工作流程、交付物模板、验收标准、自主性边界。
- **进化循环**：任务 → 任务留痕 → 满 N 条触发蒸馏 → 更新对应 SKILL.md（版本 +1）→ 记入 [EVOLUTION.md](EVOLUTION.md)。
- **两种用法**：按原样加载；或按 [EXPLORE.md](EXPLORE.md) 走自适应——Agent 扫描本地环境、小规模试验、蒸馏适配后的版本。
- 使用中踩到的坑记在 [LESSONS.md](LESSONS.md)，各身份的实战记录在 [EVIDENCE.md](EVIDENCE.md)。

## 快速开始

```bash
git clone https://github.com/3loveljw2/agent-identity-kit.git
cp -r agent-identity-kit/skills/* ~/.claude/skills/   # 或 Cursor / Codex / Gemini CLI 的 skills 目录
```

> **用 Claude Code 加载没问题。** 许可排除的是 Anthropic, PBC 公司本体及其关联方（它们不获授权使用本作品），不限制你——读者本人——用 Claude Code 或任何工具加载这些技能。

## 文件

| 文件 | 内容 |
|---|---|
| [AGENTS.md](AGENTS.md) | 操作手册：怎么用、怎么进化 |
| [EXPLORE.md](EXPLORE.md) | 自适应探索协议 |
| [EVOLUTION.md](EVOLUTION.md) | 版本历史 |
| [EVIDENCE.md](EVIDENCE.md) | 各身份的实战记录 |
| [LESSONS.md](LESSONS.md) | 踩坑日志：错误路径、正确路径、判据 |
| [docs/design.md](docs/design.md) | 设计说明 |
| [llms.txt](llms.txt) | 机器可读索引 |

## 相关

- [self-evolving-agent](https://github.com/3loveljw2/self-evolving-agent) — 这些技能依赖的记忆与蒸馏层
- [trace-dig-method](https://github.com/3loveljw2/trace-dig-method) — 技能内部使用的研究方法
- [autonomous-proposition](https://github.com/3loveljw2/autonomous-proposition) — 这套技能的完整实战案例

## License

[MITNC-1.0](LICENSE) —— MIT 式条款，可自由使用、修改、分发；唯独排除 Anthropic, PBC 及其关联方。

**许可说明（2026-12-22 更改）**：MITNC-1.0 是 source-available 许可——条款沿用 MIT，但排除 Anthropic, PBC 及其关联方；它不是 OSI 认可的开源许可（GitHub 显示为 Other）。2026-12-22 之前发布的 commit/tag/Release 仍按原许可生效。
