# EVIDENCE.md · 实证清单

> **"方法论 + 可执行载体 + 可核验证据"三件套**——2026 年 AI 内容泛滥，能打开验证的东西不多。本清单记录每个身份对应的真实场景，尽量给到能点开、能跑、能失败的核验入口。

## 为什么需要实证

GitHub 上"看起来很专业"的 AI 生成仓库越来越多。本技能包的差异化承诺：**每个能力都有真实使用记录**，不是 PPT。

## 实战证据总表

| 身份 | 实证 | 可核验方式 |
|---|---|---|
| **Technical Architect** | 为 self-evolving-agent 设计最小可执行架构（ARCHITECTURE.md：5C 模块 / 接口契约 / ADR-001 选型 / P0-P3 落地） | github.com/3loveljw2/self-evolving-agent/blob/main/ARCHITECTURE.md |
| **Implementation Engineer** | 实现 sea CLI P0（init/add/status/read，本地优先 Markdown 记忆，Typer，全类型注解），**19/19 测试通过（96.6% 覆盖率）** | github.com/3loveljw2/self-evolving-agent（sea CLI）+ 测试记录 |
| **Quality Reviewer** | 建立 sea 测试套件（自动分层/强制层级/非法输入/读写回环/统计），独立于实现者审查 | 同上，tests 可复现 |
| **Technical Writer** | 3 仓库 llms.txt + README 优化（60 秒原则/Quick Start） | 3 个仓库根目录可见 |
| **Release Engineer** | 主页 LICENSE 补全（CC BY 4.0 官方文本）、版本与存档规范 | github.com/3loveljw2/3loveljw2/LICENSE |
| **Demo Engineer** | 个人主页 v5.x 三主题×三语言×粒子交互（本技能包产出的作品集） | frosty-acorn-peqs.here.now |
| **Planner** | 开源技术团队需求挖掘（3 思维子代理 + 溯源深挖法 → 10 身份清单） | 本仓库的诞生过程 |
| **Memory Curator** | AGENTS.md 进化协议 + 任务记录体系（从 2026-08 起每条任务留痕，含失败与修正） | 格式公开，内容私有 |
| **Security Auditor** | 软著红线管理（可运行代码先软著后开源）、发布物三必存规范 | 软著材料档案 |
| **Community Maintainer** | 发布文案包 6 渠道 + 平台发布执行（CSDN/掘金/知乎/微博） | 各平台已发布内容 |

## 母系统实证（技能包管理的系统真实在跑）

不看做了多少，看每件事逼出了什么：

| 真实场景 | 逼出来的能力 | 核验入口 |
|---|---|---|
| 多科目试卷库的日常运维 | 下载、去重、索引、打标的全流程自动化 | 流程文档 |
| 出卷（人机决策分离） | 生成与判断分离、答案独立复核、成品级复验 | 流程文档 + 可跑测试 |
| 多页站点的持续迭代 | 设计系统、响应式适配、发布与回滚 | 站点可访问 |
| 每天的任务留痕 | 每条任务都写下来，包括走错的路与怎么发现的 | 格式公开，内容私有 |

> ⚠️ **私有产物边界**：以上四个场景运行于个人私有系统。原始数据（试卷全文、任务日志原文）不公开——涉及个人隐私与在先权利保护。公开仓库中可核验的是：流程文档（ARCHITECTURE／README／llms.txt）、测试套件（可复现）、可访问的站点。需要更深核验时，可提供脱敏样本（任务日志摘录、索引结构示例）。

## 更新规则

- 每个身份每完成一个新的真实任务 → 追加一行到本清单
- 只记录**可核验**的实证（有链接/有文件/可复现），不记录口头声称
- 与 EVOLUTION.md 联动：进化必有实证，实证推动进化
