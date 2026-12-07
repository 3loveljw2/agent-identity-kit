# LESSONS.md · 踩坑日志（组织伤疤）

> **这些技能不是 PPT——它们是从真实踩坑里长出来的。** 本日志公开记录这个技能包及其母系统的真实错误与教训（不写乱代码，写"为什么错、怎么避免"）。定期更新。
> 格式：情境 → 坑 → 教训 → 规则。每条都真实发生、可溯源。

## 第一批（2026-08，真实记录）

### 1. 网页发布：创建 vs 更新分不清（here.now）
- **情境**：更新个人主页，误用 PUT 到不存在的 slug
- **坑**：PUT /publish/{slug} 对不存在 slug 返回 404；POST /publish 会**新建**站点——更新已有站点时误用 POST 会生成重复站
- **教训**：发布/更新前必须确认目标站点是否存在
- **规则**：更新=PUT 同 slug；新建=POST；发布前查清单（release-engineer / web-publisher）

### 2. 网页发布：Content-Type 错误（here.now）
- **情境**：上传 HTML 没带 `text/html; charset=utf-8`
- **坑**：浏览器不渲染，直接下载文件
- **教训**：预签名 URL 上传必须带正确 Content-Type；修复后浏览器缓存旧响应要无痕验证
- **规则**：上传链路 Content-Type 清单化（release-engineer）

### 3. GitHub：Contents API 更新文件必须带 sha
- **情境**：更新 README 报 422 "sha wasn't supplied"
- **坑**：Contents API 更新已有文件必须传当前 sha，创建新文件才不需要
- **规则**：先 GET 拿 sha 再 PUT（implementation-engineer / release-engineer）

### 4. GitHub：git push 被网络环境阻断
- **情境**：git push 到 github.com:443 连接超时
- **坑**：部分网络环境下 git 协议不通，但 HTTPS API 可用
- **规则**：Contents API 单文件上传最稳；git 用 `http.version HTTP/1.1` 缓解 TLS 中断（release-engineer）

### 5. 知识库：上传工具无目标文件夹参数
- **情境**：upload_file.py 上传文件到根目录，需再移动
- **坑**：上传脚本无 folder_id 参数，文件落在根目录，必须二次 move_knowledge 归位
- **规则**：批量上传=传根目录→批量移动；移动后必须复查归属（memory-curator）

### 6. 文件操作：并行写入目录竞争
- **情境**：并行 file_write 创建同一目录下多个文件
- **坑**：目录竞争导致部分文件"显示成功实际丢失"（500 file exists）
- **规则**：先 mkdir 目录再逐个写文件；写后复查文件存在（implementation-engineer）

### 7. 软著：许可证选型错误
- **情境**：给方法论文档仓库配 CC BY 4.0，GitHub 显示 NOASSERTION
- **坑**：CC BY 4.0 是文档许可证，不适合代码；381 字节中文简介不是官方法定文本，GitHub 不识别
- **教训**：文档=CC BY 4.0（官方全文）；代码=MIT/Apache；软著=可运行代码先登记后开源
- **规则**：许可证选型四问（能否闭源/专利/目标用户/生态兼容）（release-engineer）

### 8. 粒子特效：排斥模型天然"保持距离"
- **情境**：光标粒子想做出"光晕围绕"效果，第一版用排斥力
- **坑**：排斥模型粒子永远离光标 3-4cm，用户反馈"离得远"
- **教训**：要"围绕/晕染"必须用吸引模型 + 最小距离防塌缩 + 切向环绕
- **规则**：交互效果先明确"吸引/排斥/混合"再写物理（demo-engineer）

### 9. 粒子特效：拖曳力过强粒子被甩飞
- **情境**：吸引模型后鼠标快速移动，粒子团冲到远处停下
- **坑**：拖曳系数 0.14 过大 + 回复阻尼 3% 太慢，粒子带着惯性飞出去
- **教训**：拖曳减半（0.06）+ 光标附近回复增强（8%）+ 速度上限
- **规则**：交互物理参数要测"快速移动"边界（demo-engineer）

### 10. 软著：未成年人申请需监护材料
- **情境**：规划软著提交时漏掉未成年人身份的特殊要求
- **坑**：著作权人未成年必须：监护人知悉函 + 户口本 + 监护人身份证 + 签章页共签
- **规则**：软著材料清单先按申请人身份（未成年/成年）分支核对（memory-curator）

### 11. 平台发布：新账号冷启动无反应
- **情境**：知乎/掘金发布后没流量
- **坑**：新号无粉丝 = 无初始曝光 = 平台不推（正常冷启动，非内容问题）
- **教训**：中文长尾渠道是慢热；真正的爆发场是 HN/Reddit；微博 AI 评论是平台机制不是认可
- **规则**：发布预期管理：新号冷启动定律（community-maintainer）

## 更新规则

- 每季度或每 10 条真实任务后整理一批
- 每条必须：真实发生 + 可溯源（任务记录编号/仓库链接）
- 与 EVOLUTION.md 联动：踩坑蒸馏出的规则 → 写回对应 SKILL.md
- 只记"教训"不记"敏感信息"（密钥/隐私永不出现在本日志）

## 12. 测试数量三处不一致（2026-08-15，外部评审抓出）
仓库同时存在三处测试数字：CHANGELOG/主页"10/10"、spec-001-cli.md"7 个用例"、EVIDENCE.md"7/7"。外部 AI 评审逐文件核验时发现。教训：**数字必须单一事实源**——测试数量变更时，同步所有引用它的文件（spec/CHANGELOG/EVIDENCE/README）；或引用处写"测试见 tests/"而非具体数字。

---

# LESSONS.md · Lessons Log / Organizational Scars (English Version)

> **These skills are not slides — they grew out of real pits.** This log publicly records the kit's and its mother system's real mistakes and lessons (not bad code — "why it was wrong, how to avoid it"). Updated regularly.
> Format: context → pit → lesson → rule. Every entry really happened and is traceable.

## Batch 1 (2026-08, real records)

**1. Web publishing: create vs update confusion (here.now)** — updating the homepage, mistakenly PUT to a nonexistent slug; POST creates a *new* site. → Rule: confirm the target exists before publishing; update = PUT same slug; new = POST; check the list first (release-engineer / web-publisher).

**2. Web publishing: wrong Content-Type (here.now)** — uploading HTML without `text/html; charset=utf-8`; the browser downloads instead of rendering. → Rule: Content-Type checklist for the upload path; verify in an incognito window (old cache).

**3. GitHub: Contents API updates need the sha** — 422 "sha wasn't supplied"; updates to existing files must pass the current sha. → Rule: GET the sha first, then PUT (implementation-engineer / release-engineer).

**4. GitHub: git push blocked by the network** — github.com:443 timeouts in some networks while HTTPS APIs still work. → Rule: single-file uploads via the Contents API are most reliable; use `http.version HTTP/1.1` to mitigate TLS drops (release-engineer).

**5. Knowledge base: uploader had no target-folder parameter** — files landed in the root and needed a second move. → Rule: batch upload = root → batch move → verify ownership after moving (memory-curator).

**6. File ops: parallel-write directory race** — parallel file_write to one directory: "success" but files lost (500 file exists). → Rule: mkdir first, then write files one by one; verify existence after writing (implementation-engineer).

**7. Copyright: wrong license selection** — CC BY 4.0 is a document license, not code; a 381-byte Chinese blurb is not the official text and GitHub shows NOASSERTION. → Rule: docs = CC BY 4.0 (official full text); code = MIT/Apache; runnable code registered before open-sourcing (release-engineer).

**8. Particles: repulsion models naturally "keep distance"** — halo effect needed attraction + minimum distance + tangential orbit. → Rule: define attract / repel / mix before writing the physics (demo-engineer).

**9. Particles: drag too strong, particles flung away** — drag 0.14 too high + 3% damping too slow. → Rule: halve drag (0.06), boost near-cursor recovery (8%), cap velocity; test the fast-move boundary (demo-engineer).

**10. Copyright: minors need guardian materials** — a minor copyright holder needs: guardian acknowledgment letter + household register + guardian ID + co-signed pages. → Rule: branch the materials checklist by applicant identity (minor / adult) (memory-curator).

**11. Platform publishing: new-account cold start** — Zhihu/Juejin posts with no traffic is normal cold start, not a content problem. → Rule: manage launch expectations — the real breakout arenas are HN / Reddit (community-maintainer).

**12. Inconsistent test counts in three places (2026-08-15, caught by external review)** — the repo showed "10/10" in CHANGELOG/homepage, "7 cases" in spec-001-cli.md, and "7/7" in EVIDENCE.md. Lesson: **numbers need a single source of truth** — when test counts change, sync every file that references them (spec/CHANGELOG/EVIDENCE/README), or reference "see tests/" instead of specific numbers.

## Update rules

- Every quarter or after 10 real tasks, organize one batch
- Each entry must be: real + traceable (task-record number / repo link)
- Linked with EVOLUTION.md: distilled rules from pits → written back into the matching SKILL.md
- Only lessons recorded, never sensitive info (keys / privacy never appear in this log)
